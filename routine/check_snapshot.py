"""Select a committed, coherent source for a Matchup Score sheet refresh."""

import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import subprocess


def select_snapshot(repo, ref, now):
    def git(*args):
        return subprocess.check_output(
            ["git", "-C", str(repo), *args], text=True, timeout=30
        ).strip()

    def read_json(commit, name):
        return json.loads(git("show", f"{commit}:{name}"))

    def timestamp(value):
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if result.tzinfo is None:
            raise ValueError("Build timestamp is missing its time zone")
        return result

    if git("rev-parse", "--is-shallow-repository") == "true":
        raise ValueError("Fetch the full main history before checking the snapshot")
    revision = git("rev-parse", "--verify", f"{ref}^{{commit}}")
    latest = read_json(revision, "build_status.json")
    using_fallback = latest["ok"] is False
    search_from = revision
    while search_from:
        # Stop at the first usable status instead of scanning years of history
        # before checking the status at the tip.
        data_revision = git(
            "log", "-1", "--first-parent", "--format=%H", search_from, "--", "build_status.json"
        )
        if not data_revision:
            raise ValueError("No successful build found in this revision's history")
        success = read_json(data_revision, "build_status.json")
        if success["ok"] is True:
            break
        if not using_fallback:
            raise ValueError("No successful build found in this revision's history")
        parents = git("show", "-s", "--format=%P", data_revision).split()
        search_from = parents[0] if parents else None
    else:
        raise ValueError("No successful build found in this revision's history")

    changes = git("diff", "--name-only", data_revision, revision, "--").splitlines()
    data_changes = [
        name for name in changes
        if name not in {"build_status.json", "README.md"} and not name.startswith("routine/")
    ]
    if data_changes:
        raise ValueError("Data changed after the last successful build: " + ", ".join(data_changes))

    meta = read_json(data_revision, "meta.json")
    built = timestamp(meta["built_at_utc"])
    success_time = timestamp(success["at_utc"])
    week = int(meta["opp_week"])
    if not (built <= success_time <= now) or now - built > timedelta(hours=30):
        raise ValueError("Last successful build is too old or has inconsistent timestamps")
    if success.get("week", week) != week:
        raise ValueError("Success status and data have different matchup weeks")
    if using_fallback and not (success_time < timestamp(latest["at_utc"]) <= now):
        raise ValueError("Failure was not recorded after the selected successful release")

    return {
        "mode": "last_good" if using_fallback else "current",
        "source_revision": data_revision,
        "checked_revision": revision,
        "week": week,
        "built_at_utc": meta["built_at_utc"],
        "failure_at_utc": latest["at_utc"] if using_fallback else None,
        "error": latest.get("error") if using_fallback else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ref", nargs="?", default="HEAD")
    args = parser.parse_args()
    try:
        result = select_snapshot(Path.cwd(), args.ref, datetime.now(timezone.utc))
    except (KeyError, TypeError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Sheet refresh held: {error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
