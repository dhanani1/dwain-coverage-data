"""Offline comparison for the incumbent Google Sheets connector. No network or writes to Sheets."""
import argparse, csv, io, json, math, os, re, subprocess, sys
from pathlib import Path
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

WR, RB, COV = 1215298671, 761799644, 1249688735
# id -> (csv, source width, key column or None if order is required)
SPEC = {
    777001 + i: x
    for i, x in enumerate(
        [
            ("data", 84, None),
            ("def", 24, None),
            ("fav", 9, None),
            ("extra", 35, None),
            ("align", 5, None),
            ("qb", 122, 0),
            ("rb", 135, 0),
            ("manzone", 80, None),
            ("shadow_cb", 15, None),
            ("shadow_wr", 14, None),
            ("shadow_week", 11, None),
            ("matchup", 43, 0),
            ("fp", 17, 0),
            ("mug", 16, 0),
        ]
    )
}
SPEC.update({COV: ("averages", 2, 0), WR: ("Receiving", 80, 1), RB: ("RBEff", 55, 1)})
PARTS = {
    "1": [777001, 777002, 777003, 777005, COV],
    "2": [777004, 777008],
    "3": [777006, 777007, 777009, 777010, 777011, 777012, 777013],
    "4": [WR, RB],
    "mug": [777014],
    "5": list(SPEC),
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def scalar(x):
    if x is None or x == "":
        return ""
    need(type(x) in (float, int, str), "invalid type")
    if type(x) is str:
        need(
            not x.lstrip().startswith(("=", "#REF!", "#N/A", "#VALUE!", "#DIV/0!")),
            "formula or error in data",
        )
        if re.fullmatch(r"[+-]?(?:[0-9]+(?:[.][0-9]*)?|[.][0-9]+)%", x):
            return round(float(x[:-1]) / 100, 12)
    try:
        y = float(x)
    except ValueError:
        return x
    need(math.isfinite(y), "nonfinite")
    return y


def read_json(s):
    # Unwrap both tool-result persistence and inline connector answers.
    while True:
        if isinstance(s, str):
            s = json.loads(s)
            continue
        if (
            isinstance(s, list)
            and len(s) == 1
            and isinstance(s[0], dict)
            and "text" in s[0]
        ):
            s = s[0]["text"]
            continue
        if isinstance(s, dict):
            need(
                not (s.get("error") or s.get("isError") or s.get("truncated")),
                "incomplete read",
            )
            for key in ("structuredContent", "content", "result", "text"):
                if s.get(key) is not None:
                    s = s[key]
                    break
            else:
                return s
            continue
        return s


def rows(obj):
    obj = read_json(obj)
    if isinstance(obj, dict):
        need(obj.get("majorDimension", "ROWS") == "ROWS", "row major required")
        obj = obj["values"]
    need(
        isinstance(obj, list) and all(isinstance(r, list) for r in obj),
        "missing values",
    )
    return obj


def matrix(a, w):
    need(all(len(r) <= w for r in a), "unexpected width")
    return [[scalar(x) for x in r] + [""] * (w - len(r)) for r in a]


def unique(a, k):
    z = {r[k]: r for r in a[1:]}
    need(len(z) == len(a) - 1 and "" not in z, "missing or duplicate key")
    return z


def git(*args):
    return subprocess.check_output(["git", *args], text=True, timeout=35)


def inputs(rev):
    def get(name):
        return list(csv.reader(io.StringIO(git("show", rev + ":" + name + ".csv"))))

    b = {i: get("t2_" + name) for i, (name, _, _) in SPEC.items() if i < 777015}
    b[COV] = [[r[0], r[-1]] for r in b[777002]]
    b[777002] = [r[:-1] for r in b[777002]]
    for i, r in b.items():
        need(r and all(len(x) == SPEC[i][1] for x in r), "CSV shape " + str(i))
    ids = [r[0] for r in b[777001][1:]]
    need(
        len(ids) > 0
        and len(ids) == len(set(ids))
        and all([r[0] for r in b[k][1:]] == ids for k in (777003, 777004, 777005)),
        "T2 identities",
    )
    need(
        len(b[COV]) == 33 and all(x[61] == y[8] for x, y in zip(b[777001], b[777003])),
        "opponent join",
    )
    return b, unique(matrix(get("player_meta"), 3), 0)


def external(i, source, display, patch):
    w = SPEC[i][1]
    start, size = (72, 8) if i == WR else (47, 4)
    need(len(display) == len(source), "source display alignment")
    out = []
    for n, r in enumerate(source):
        if not r or not r[0]:
            continue
        x = matrix([r], w)[0]
        if n:
            if x[1] in patch:
                x[2:4] = patch[x[1]][1:3]
            for k in range(size):
                v = x[start + k]
                if isinstance(v, float):
                    d = scalar(display[n][k])
                    need(type(d) is float, "invalid displayed number")
                    x[start + k] = round(d, 12)
        out.append(x)
    need(len(out) > 1 and out[0][1] == "player_id", "external source")
    return out


def compare(i, live, want):
    name, w, k = SPEC[i]
    a = matrix(live, w)
    b = matrix(want, w)
    need(a and b, name + " missing read")
    if k is not None:
        ma = unique(a, k)
        mb = unique(b, k)
        need(
            ma.keys() == mb.keys(),
            name + " changed identities, use owned rollover procedure",
        )
        b = [b[0]] + [mb[x[k]] for x in a[1:]]
    need(len(a) == len(b), name + " row extent")
    if i in (777001, 777002, 777003, 777004, 777005, 777008):
        j = 1 if i == 777008 else 0
        need(
            [r[j] for r in a[1:]] == [r[j] for r in b[1:]],
            name + " order, use rollover procedure",
        )
    counts = 0
    diff_rows = set()
    spans = []
    for n, (x, y) in enumerate(zip(a, b)):
        values = None
        for j, (old, new) in enumerate(zip(x, y)):
            if old == new:
                values = None
                continue
            counts += 1
            diff_rows.add(n + 1)
            if i not in PARTS["1"] + [777007]:
                continue
            need(
                j > 0
                and (
                    n > 0 or isinstance(new, str) and re.fullmatch("Wk[0-9]+ Opp", new)
                ),
                "unexpected header or ID",
            )
            if values is None:
                values = []
                spans.append(
                    {
                        "updateCells": {
                            "start": {"sheetId": i, "rowIndex": n, "columnIndex": j},
                            "fields": "userEnteredValue",
                            "rows": [{"values": values}],
                        }
                    }
                )
            values.append(
                {}
                if new == ""
                else {
                    "userEnteredValue": {
                        "stringValue" if isinstance(new, str) else "numberValue": new
                    }
                }
            )
    return (
        dict(
            rows=len(a),
            differences=counts,
            affected=len(diff_rows),
            examples=sorted(diff_rows)[:12],
        ),
        spans,
    )


def derived(wr, b):
    maps = {
        i: unique(matrix(b[i], SPEC[i][1]), 0) for i in [777001, 777003, 777004, 777005]
    }
    # E:L, CK:FO, FS:GZ. Treat missing numeric lookups like IFERROR(N(...),0).
    groups = [(4, 777003, 4), (8, 777005, 4), (88, 777001, 83), (174, 777004, 34)]
    errors = checked = 0
    for row in wr[1:]:
        for start, i, length in groups:
            src = maps[i].get(scalar(row[1]))
            for k in range(length):
                v = src[k + 1] if src else ""
                if not (i == 777001 and k == 60) and not isinstance(v, float):
                    v = 0.0
                checked += 1
                if scalar(row[start + k] if start + k < len(row) else "") != v:
                    errors += 1
    return {"cells": checked, "differences": errors}


def audit(part, data, b, patch):
    report = {}
    batch = []
    failures = {}
    for i in PARTS[part]:
        try:
            a = rows(data[str(i)])
            if i in (WR, RB):
                b[i] = external(
                    i,
                    rows(data["source" + str(i)]),
                    rows(data["display" + str(i)]),
                    patch,
                )
            if i == WR:
                if part == "5":
                    report["Receiving_lookups"] = derived(a, b)
                    need(
                        a[0][4:12] == b[777003][0][1:5] + b[777005][0][1:5],
                        "lookup headers",
                    )
                    need(
                        [r[172] for r in a[:8]]
                        == ["'T2 Fav'!K2", "'T2 Fav'!L2", "BYE", "'T2 Data'!CH2:CN5"]
                        + ["'T2 Align'!" + k + "2" for k in "GHIJ"],
                        "pointers",
                    )
                a = [r[:4] + r[12:88] for r in a]
            report[str(i)], spans = compare(i, a, b[i])
            if part in ("1", "3"):
                batch += spans
        except (ValueError, KeyError, IndexError, TypeError) as e:
            failures[str(i)] = str(e)[:150]
    total = sum(v["differences"] for v in report.values())
    return {
        "checks": report,
        "failures": failures,
        "differences": total,
        "matched": sum(
            str(i) in report and not report[str(i)]["differences"] for i in PARTS[part]
        ),
        "ok": not failures and total == 0,
    }, [] if failures else batch


def cycle(check, now=None):
    zone = ZoneInfo("America/Chicago")
    t = (now or datetime.now(zone)).astimezone(zone)
    built = datetime.fromisoformat(check["built_at_utc"].replace("Z", "+00:00"))
    slots = [
        (t - timedelta(days=d)).replace(hour=h, minute=15, second=0, microsecond=0)
        for d in (0, 1)
        for h in (9, 13, 17)
    ]
    latest = max(x for x in slots if x <= t)
    need(
        built.tzinfo is not None and latest <= built <= t,
        "missing build for latest Chicago production slot",
    )
    return latest.isoformat()


def main():
    os.umask(0o077)
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("part", choices=PARTS)
    p.add_argument("revision")
    p.add_argument("directory", type=Path)
    p.add_argument("--plan", type=Path)
    args = p.parse_args()
    check = json.loads(
        subprocess.check_output(
            [sys.executable, "routine/check_snapshot.py", "FETCH_HEAD"], text=True
        )
    )
    need(
        check["mode"] == "current" and check["source_revision"] == args.revision,
        "release hold or pin drift",
    )
    check["slot"] = cycle(check)
    base = args.directory
    d = {f.stem: f.read_text() for f in base.glob("*.json")}
    result, batch = audit(args.part, d, *inputs(args.revision))
    if args.plan:
        need(args.part in ("1", "3") and not result["failures"], "unsafe plan")
        with args.plan.open("x") as f:
            json.dump({"requests": batch}, f, separators=(",", ":"), allow_nan=False)
    print(json.dumps(dict(result, pin=check, spans=len(batch)), separators=(",", ":")))
    return 0 if result["ok"] else 2


if __name__ == "__main__":
    sys.exit(main())
