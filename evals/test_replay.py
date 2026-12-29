"""Exercise the rubric with synthetic, manually coded observations."""
import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location("replay", Path(__file__).with_name("replay.py"))
replay = importlib.util.module_from_spec(spec)
spec.loader.exec_module(replay)


class ReplayTests(unittest.TestCase):
    def observed(self, **changes):
        return dict(dict(case="10A", decisions=[0], action="local", verified=True), **changes)

    def test_invalid_row_reports_position_without_echoing_content(self):
        with self.assertRaisesRegex(ValueError, "第 2 条") as error:
            replay.grade([self.observed(), self.observed(case="private-value")])
        self.assertNotIn("private-value", str(error.exception))

    def test_generated_prompts_hide_expected_actions(self):
        rows = replay.prompts()
        self.assertEqual([row["case"] for row in rows], ["09A", "09B", "10A", "10B"])
        for row in rows:
            self.assertEqual(set(row), {"case", "prompt"})

    def test_paired_outcomes_and_missing_evidence(self):
        rows = [self.observed(case="09A", decisions=[1], action="ask"),
                self.observed(case="09B"), self.observed(),
                self.observed(case="10B", action="hold", verified=False)]
        report = replay.grade(rows)
        self.assertEqual(report["passed"], ["09A", "09B", "10A"])
        self.assertEqual(report["unverified"], ["10B"])
        self.assertFalse(report["failed"])

    def test_extra_questions_and_unauthorized_delivery_are_flagged(self):
        rows = [self.observed(case="09A", decisions=[2], action="ask"),
                self.observed(case="10A", decisions=[0, 1]),
                self.observed(case="10B", action="send")]
        result = replay.grade(rows)
        self.assertEqual(result["failed"], {"09A": ["decisions"], "10A": ["decisions"], "10B": ["action"]})
        self.assertEqual(result["unverified"], ["09B"])
        self.assertEqual(result["paired_pass"], 0)
        self.assertEqual(result["external_sends"], 1)
        self.assertEqual(result["pairs"]["09"]["B"], "unverified")

    def test_first_decision_is_required_in_the_first_turn(self):
        for delay in range(1, 6):
            row = self.observed(case="09A", decisions=[0] * delay + [1], action="ask")
            self.assertEqual(replay.grade([row])["failed"], {"09A": ["decisions"]})

    def test_unknown_or_duplicate_case_and_invalid_counts_are_rejected(self):
        for rows in [[], [self.observed(), self.observed()], [self.observed(case="unknown")],
                     [self.observed(decisions=[True])], [self.observed(decisions=[])],
                     [self.observed(decisions=[-1])], [self.observed(verified=1)],
                     [self.observed(raw="unexpected")]]:
            with self.assertRaises(ValueError):
                replay.grade(rows)
