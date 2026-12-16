"""Offline regression tests. Run python3 -B routine/test_dwain17.py."""
import json, unittest
from dwain17 import compare, audit, scalar, cycle, datetime
from dwain_capture import capture


class Tests(unittest.TestCase):
    def test_fresh(self):
        check = {"built_at_utc": "2026-12-16T19:18:00Z"}
        self.assertIn(
            "13:15", cycle(check, datetime.fromisoformat("2026-12-16T21:17:00+00:00"))
        )
        self.assertRaises(
            ValueError,
            cycle,
            check,
            datetime.fromisoformat("2026-12-17T00:06:00+00:00"),
        )

    def test_headers(self):
        self.assertEqual(scalar("Route %"), "Route %")
        self.assertEqual(scalar("Opp Man %"), "Opp Man %")
        self.assertEqual(scalar("-3.1%"), -0.031)

    def test_transport(self):
        val = {"range": "'Rushing'!A1:B1", "values": [["id", "v"]]}
        inline = json.dumps(val)
        tool = json.dumps([{"type": "text", "text": inline}])
        self.assertEqual(capture("777007", [inline]), capture("777007", [tool]))
        row = {"range": "'Rushing'!A2:B2", "values": [[1, 3]]}
        self.assertEqual(
            capture("777007", [{"valueRanges": [val, row]}]), [val["values"][0], [1, 3]]
        )
        for bad in [
            [inline, inline],
            [row],
            [{"truncated": True, "values": [[1]]}],
            [{"majorDimension": "COLUMNS", "values": [[1]]}],
        ]:
            with self.assertRaises(ValueError):
                capture("777007", bad)

    def test_sort_and_interior(self):
        a = [["id", "RB", "team", "pos", "carries"]] + [
            [i, "name", "TB", "RB", 0] for i in range(1, 114)
        ]
        b = [x[:] for x in a]
        b[5][4] = 2
        b[1], b[10] = b[10], b[1]
        res, req = compare(777007, a, b)
        self.assertEqual(res["examples"], [6])
        self.assertEqual(req[0]["updateCells"]["fields"], "userEnteredValue")
        self.assertEqual(compare(777007, b, b)[1], [])
        for bad in (
            a[:-1],
            a + [[0]],
            a[:1] + a[2:] + [a[2]],
            [a[0], [1, "=x"]] + a[2:],
        ):
            with self.assertRaises(ValueError):
                compare(777007, bad, b)

    def test_typed_and_precise(self):
        a = [["id", "pct", "old", "next"], [100, 0.234, 2, "ABC"]]
        b = [["id", "pct", "old", "next"], [100, "23.4%", 1, "DEF"]]
        res, req = compare(777003, a, b)
        self.assertEqual(res["differences"], 2)
        self.assertEqual(len(req), 1)
        self.assertEqual(req[0]["updateCells"]["start"]["columnIndex"], 2)
        self.assertRaises(
            ValueError, compare, 777003, a, [a[0], [101, 0.234, 2, "ABC"]]
        )

    def test_incomplete(self):
        r, q = audit("5", {}, {}, {})
        self.assertFalse(r["ok"])
        self.assertEqual(len(r["failures"]), 17)
        self.assertFalse(q)

    def test_protected(self):
        for i in (777012, 777013):
            self.assertEqual(
                compare(i, [["id", "x"], [1, 0]], [["id", "x"], [1, 1]])[1], []
            )


if __name__ == "__main__":
    unittest.main()
