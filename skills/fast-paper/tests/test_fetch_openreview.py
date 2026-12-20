import unittest
from unittest import mock
import urllib.error
import pathlib
import sys

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import fetch_openreview as fo


class TestFetchOpenReview(unittest.TestCase):
    def test_allocate_quotas_ten(self) -> None:
        self.assertEqual(fo.allocate_quotas(10, 3), [4, 3, 3])
        self.assertEqual(sum(fo.allocate_quotas(10, 3)), 10)

    def test_is_accepted_submission_filters_rejections(self) -> None:
        rejected = {"content": {"venueid": {"value": "ICLR.cc/2026/Conference/Rejected_Submission"}, "venue": {"value": "Submitted to ICLR 2026"}}}
        withdrawn = {"content": {"venueid": {"value": "ICLR.cc/2026/Conference/Withdrawn_Submission"}, "venue": {"value": "ICLR 2026 Withdrawn"}}}
        accepted = {"content": {"venueid": {"value": "ICML.cc/2026/Conference"}, "venue": {"value": "ICML 2026 spotlight"}}}
        self.assertFalse(fo._is_accepted_submission(rejected))
        self.assertFalse(fo._is_accepted_submission(withdrawn))
        self.assertTrue(fo._is_accepted_submission(accepted))

    def test_candidate_years(self) -> None:
        self.assertEqual(fo._candidate_years(2026), [2026, 2025])

    def test_collect_papers_surfaces_network_errors(self) -> None:
        err = urllib.error.URLError("blocked by policy")
        with mock.patch.object(fo, "_search_openreview", side_effect=err):
            with self.assertRaises(RuntimeError) as ctx:
                fo.collect_papers("protein design", total=10, base_year=2026)
        self.assertIn("blocked by policy", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
