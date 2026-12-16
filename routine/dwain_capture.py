"""Store Sheets get_values / batch_get_values as exact, ordered, bounded column-A reads."""
import argparse, json, os, re, sys
from pathlib import Path
from dwain17 import SPEC, WR, RB, need, read_json, rows


def collect(files):
    for s in files:
        obj = read_json(s)
        group = obj.get("valueRanges", [obj]) if isinstance(obj, dict) else [obj]
        for sub in group:
            yield (sub.get("range") if isinstance(sub, dict) else None), rows(sub)


def capture(label, files):
    where = re.fullmatch(r"(source|display)?([0-9]+)", label)
    need(where is not None, "use a sheetId or source/display and destination sheetId")
    kind = where[1]
    i = int(where[2])
    need(i in SPEC and (not kind or i in (WR, RB)), "unknown sheet")
    start = ("BU" if i == WR else "AV") if kind == "display" else "A"
    output = []
    title = None
    for a1, block in collect(files):
        if a1:
            a = re.fullmatch(r"(.+)!([A-Z]+)([0-9]+):[A-Z]+[0-9]+", a1.replace("$", ""))
            need(
                a and a[2] == start and int(a[3]) == 1 + len(output),
                "wrong start, gap or overlap",
            )
            if title is None:
                title = a[1]
            need(title == a[1], "mixed sheets")
        need(block, "empty or truncated chunk")
        output.extend(block)
    need(output, "empty capture")
    return output


def main():
    os.umask(0o077)
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path)
    p.add_argument("label")
    p.add_argument(
        "files", nargs="+", help="ordered tool results, or - for inline JSON on stdin"
    )
    opts = p.parse_args()
    result = capture(
        opts.label,
        (sys.stdin.read() if f == "-" else Path(f).read_text() for f in opts.files),
    )
    opts.directory.mkdir(mode=0o700, exist_ok=True)
    with (opts.directory / (opts.label + ".json")).open("x") as f:
        json.dump(result, f, separators=(",", ":"), allow_nan=False)
    print(opts.label, len(result), max(map(len, result)))


if __name__ == "__main__":
    main()
