import datetime as dt
import unittest
import xml.etree.ElementTree as ET
from scripts.generate_stats import collect, summarize, render_svg


def item(i, owner="external", repo="example"):
    return {"id": i, "user": {"login": "XiaoArnav"},
            "repository_url": f"https://api.github.com/repos/{owner}/{repo}",
            "pull_request": {}}


def response(items, total=None, incomplete=False):
    return {"items": items, "total_count": len(items) if total is None else total,
            "incomplete_results": incomplete}


class ProfileTests(unittest.TestCase):
    def test_external_counts(self):
        stats = summarize(["XiaoArnav/mine", "xiaoarnav/other", "a/p", "a/p", "b/q"])
        self.assertEqual(stats, {"total": 5, "external": 3, "repos": 2,
                                 "top": [("a/p", 2), ("b/q", 1)]})

    def test_pagination(self):
        def search(q, page):
            self.assertIn("is:public", q)
            return response([item(i) for i in (range(100) if page == 1 else range(100, 110))], 110)
        self.assertEqual(len(collect(search)), 110)

    def test_date_partition(self):
        first = dt.date(2026, 1, 1)
        last = dt.date(2026, 1, 2)
        def search(q, page):
            if "2026-01-01..2026-01-02" in q:
                return response([], 1001)
            return response([item(1 if "2026-01-01.." in q else 2)])
        self.assertEqual(len(collect(search, start=first, end=last)), 2)

    def test_incomplete_fails(self):
        with self.assertRaises(RuntimeError):
            collect(lambda q, p: response([], incomplete=True))

    def test_count_mismatch_fails(self):
        with self.assertRaises(RuntimeError):
            collect(lambda q, p: response([], 1))

    def test_duplicates_fail(self):
        with self.assertRaises(RuntimeError):
            collect(lambda q, p: response([item(1), item(1)]))

    def test_unexpected_author_fails(self):
        wrong = item(1)
        wrong["user"]["login"] = "someone-else"
        with self.assertRaises(ValueError):
            collect(lambda q, p: response([wrong]))

    def test_copilot_excluded(self):
        copilot = item(2)
        copilot["user"] = {"login": "Copilot", "id": 198982749}
        self.assertEqual(
            collect(lambda q, p: response([item(1), copilot])),
            ["external/example"]
        )

    def test_duplicate_copilot_rejected(self):
        copilot = item(2)
        copilot["user"] = {"login": "Copilot", "id": 198982749}
        with self.assertRaises(RuntimeError):
            collect(lambda q, p: response([copilot, copilot]))

    def test_unrecognized_copilot_identity_rejected(self):
        wrong = item(2)
        wrong["user"] = {"login": "Copilot", "id": 123}
        with self.assertRaises(ValueError):
            collect(lambda q, p: response([wrong]))

    def test_copilot_issue_rejected(self):
        copilot = item(2)
        copilot["user"] = {"login": "Copilot", "id": 198982749}
        del copilot["pull_request"]
        with self.assertRaises(ValueError):
            collect(lambda q, p: response([copilot]))

    def test_svg_well_formed_and_escaped(self):
        stats = summarize(["other/a&b", "another/<tag>"])
        for theme in ("dark", "light"):
            data = render_svg(stats, theme, "2026-12-27")
            ET.fromstring(data)
            self.assertIn("a&amp;b", data)
            self.assertNotIn("<tag>", data)

    def test_placeholder_does_not_assert_zero(self):
        self.assertIn("Awaiting the first successful", render_svg(None, "dark"))

    def test_empty_actual_result(self):
        data = render_svg(summarize([]), "light", "2026-12-27")
        self.assertIn("No qualifying external", data)
        ET.fromstring(data)


if __name__ == "__main__":
    unittest.main()
