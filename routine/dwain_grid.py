"""Convert incumbent Sheets get_spreadsheet grid reads into dwain17 input. No API calls."""
import argparse, json, os, sys
from pathlib import Path
from dwain17 import WR, RB, COV, SPEC, PARTS, need, read_json

BOOK = "1O8Yxz4Z5FNdaGXVpDv75ght2AA-ZrDZvuAZ0Vq__aps"
SRC = "1aiHQgegShtWmxZUsJsunHquvqqPqmjA_7fnNBKtOOGY"
EXTERNAL = {"ManZone": WR, "RBEff": RB}


def raw(cell, computed):
    user = cell.get("userEnteredValue", {})
    val = cell.get("effectiveValue", {})
    need("errorValue" not in val, "calculation error")
    need(computed or "formulaValue" not in user, "formula in data area")
    if not val:
        need(
            (not user or (computed and "formulaValue" in user))
            and not cell.get("formattedValue"),
            "missing effectiveValue",
        )
        return ""
    need(len(val) == 1 and set(val) <= {"stringValue", "numberValue"}, "bad value")
    return next(iter(val.values()))


def convert(part, files):
    blocks = {}
    tails = {}
    sources = {}
    source_ends = {}
    for file in files:
        doc = read_json(file)
        need(doc.get("spreadsheetId") in (BOOK, SRC), "wrong or missing spreadsheetId")
        ext = doc["spreadsheetId"] == SRC
        for tab in doc["sheets"]:
            if not tab.get("data"):
                continue
            props = tab["properties"]
            sid = EXTERNAL.get(props["title"]) if ext else props["sheetId"]
            need(sid in PARTS[part] and (not ext or part in ("4", "5")), "wrong part")
            tag = ("source" if ext else "") + str(sid)
            identity = (props["sheetId"], props["title"])
            need(sources.setdefault(tag, identity) == identity, "identity changed")
            width = 208 if sid == WR and not ext else SPEC[sid][1]
            for block in tab["data"]:
                need(block.get("startColumn", 0) == 0, "read from column A")
                start = block.get("startRow", 0)
                grid = block.get("rowData", [])
                if ext and not grid and start > 0:
                    # Google omits rowData for an unused external grid tail.
                    source_ends[tag] = min(source_ends.get(tag, start), start)
                    continue
                need(grid and start >= 0, "empty grid")
                for pos, row in enumerate(grid, start):
                    cells = row.get("values", [])
                    need(len(cells) <= width, "out-of-scope column")
                    target = blocks.setdefault(tag, {})
                    need(pos not in target, "overlapping row chunks")
                    target[pos] = [
                        raw(c, ext or (sid == WR and (4 <= j <= 11 or j >= 88)))
                        for j, c in enumerate(cells)
                    ]
                    if ext:
                        a, b = (72, 80) if sid == WR else (47, 51)
                        out = []
                        for c in cells[a:b]:
                            need(
                                "formattedValue" in c or not c.get("effectiveValue"),
                                "missing source display",
                            )
                            out.append(c.get("formattedValue", ""))
                        blocks.setdefault("display" + str(sid), {})[pos] = out
    for tag, end in source_ends.items():
        need(tag in blocks and max(blocks[tag]) < end, "empty source chunk before data")
    need(blocks, "no grid data")
    result = {}
    for tag, byrow in blocks.items():
        need(min(byrow) == 0 and max(byrow) + 1 == len(byrow), "gap or missing header")
        rows = [byrow[i] for i in range(len(byrow))]
        if tag.isdigit():
            n = len(rows)
            while rows and all(v == "" for v in rows[-1]):
                rows.pop()
            if len(rows) < n:
                tails[tag] = [len(rows) + 1, n]
            need(
                rows and all(r and r[0] != "" for r in rows),
                "blank key or interior gap",
            )
        result[tag] = rows
    return result, tails


def main():
    os.umask(0o077)
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("part", choices=PARTS)
    p.add_argument("directory", type=Path)
    p.add_argument("files", nargs="+")
    a = p.parse_args()
    result, tails = convert(
        a.part, (sys.stdin.read() if f == "-" else Path(f).read_text() for f in a.files)
    )
    a.directory.mkdir(mode=0o700, exist_ok=True)
    need(
        all(not (a.directory / (k + ".json")).exists() for k in result),
        "use new pass directory",
    )
    for k, v in result.items():
        with (a.directory / (k + ".json")).open("x") as f:
            json.dump(v, f, allow_nan=False)
    print(
        json.dumps(
            {
                "captured": {k: len(v) for k, v in result.items()},
                "blank_tails_requiring_extent_check": tails,
            }
        )
    )


if __name__ == "__main__":
    main()
