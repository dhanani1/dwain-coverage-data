import unittest, json
from dwain_grid import BOOK, SRC, WR, convert


def doc(rows, start=0, i=777003, title="T2 Fav", book=BOOK):
    return dict(
        spreadsheetId=book,
        sheets=[
            dict(
                properties=dict(sheetId=i, title=title),
                data=[dict(startRow=start, rowData=[dict(values=r) for r in rows])],
            )
        ],
    )


def num(n):
    return dict(effectiveValue=dict(numberValue=n), formattedValue="1.2%")


class TestGrid(unittest.TestCase):
    def test_unrounded_and_tail(self):
        a = doc([[num(1), num(0.01234567)]])
        b = doc([[num(2), num(0)], [], []], 1)
        x, t = convert("1", [json.dumps([{"text": json.dumps(b)}]), a])
        self.assertEqual(x["777003"], [[1, 0.01234567], [2, 0]])
        self.assertEqual(t, {"777003": [3, 4]})

    def test_disallow(self):
        for x in [
            doc([[num(1)]], 1),
            doc([[num(1)], [], [num(3)]]),
            doc([[num(1)]], book="other"),
            doc([[num(1)]], i=777007),
            doc([[dict(formattedValue="1")]]),
            doc([[dict(effectiveValue=dict(errorValue={}))]]),
            doc([[dict(num(4), userEnteredValue={"formulaValue": "=4"})]]),
        ]:
            self.assertRaises(ValueError, convert, "1", [x])
        a = doc([[num(1)]])
        self.assertRaises(ValueError, convert, "1", [a, a])

    def test_empty_external_tail(self):
        src = doc([[num(1)] * 80], i=123, title="ManZone", book=SRC)
        tail = doc([], start=1, i=123, title="ManZone", book=SRC)
        a, _ = convert("4", [src, tail])
        self.assertEqual(len(a["source" + str(WR)]), 1)
        self.assertRaises(ValueError, convert, "4", [tail])
        self.assertRaises(
            ValueError,
            convert,
            "4",
            [
                src,
                tail,
                doc([[num(2)] * 80], start=1, i=123, title="ManZone", book=SRC),
            ],
        )
        self.assertRaises(ValueError, convert, "1", [doc([], start=1)])

    def test_empty_formula_result(self):
        empty = dict(userEnteredValue={"formulaValue": "=IF(FALSE,1," ")"})
        raw = [num(1)] * 79 + [empty]
        out, _ = convert("4", [doc([raw], i=123, title="ManZone", book=SRC)])
        self.assertEqual(out["source" + str(WR)][0][-1], "")
        self.assertRaises(ValueError, convert, "1", [doc([[num(1), empty]])])
        empty["formattedValue"] = "1.4%"
        self.assertRaises(
            ValueError, convert, "4", [doc([raw], i=123, title="ManZone", book=SRC)]
        )

    def test_external(self):
        a = doc([[num(1)] * 80], i=123, title="ManZone", book=SRC)
        x, t = convert("4", [a])
        self.assertEqual(x["display" + str(WR)][0], ["1.2%"] * 8)
        self.assertEqual(len(x["source" + str(WR)][0]), 80)


if __name__ == "__main__":
    unittest.main()
