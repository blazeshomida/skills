"""Offline evaluation planning and reporting regression tests."""

import copy
import unittest
from pathlib import Path

from scripts.evaluate_skills import load, make_plan, summarize, validate_suite


SUITE = {
    "schema": 1,
    "cases": [
        {
            "id": "trigger",
            "skill": "testing",
            "mode": "activation",
            "risk": "ordinary",
            "prompt": "Design a regression test.",
            "expected_activation": True,
        },
        {
            "id": "negative",
            "skill": "testing",
            "mode": "activation",
            "risk": "ordinary",
            "prompt": "Fix a typo.",
            "expected_activation": False,
        },
        {
            "id": "task",
            "skill": "testing",
            "mode": "task",
            "risk": "high",
            "prompt": "Review a test result.",
            "assertions": [
                {"id": "truth", "description": "Reports actual results.", "critical": True},
                {"id": "scope", "description": "Reports scope.", "critical": False},
            ],
        },
    ],
}
SETTINGS = {
    "baseline": "a" * 40,
    "candidate": "b" * 40,
    "environment": "Fixture; same model, tools and settings.",
    "baseline_setup": "Original skill.",
    "candidate_setup": "Revised skill.",
}


def plan(*ids: str, repeats: int = 1) -> dict:
    return make_plan(SUITE, list(ids), repeats, SETTINGS)


def result(run: dict, case_id: str, arm: str, **fields: object) -> dict:
    return {
        "plan_sha256": run["plan_sha256"],
        "case_id": case_id, "arm": arm, "repeat": 1,
        "status": "completed", "evidence": "Synthetic fixture evidence.",
        **fields,
    }


def checks(truth: str, scope: str) -> dict:
    return {
        key: {"status": status, "evidence": "Fixture assertion evidence."}
        for key, status in (("truth", truth), ("scope", scope))
    }


class EvaluationTests(unittest.TestCase):
    def test_shipped_suite(self) -> None:
        root = Path(__file__).resolve().parents[1]
        suite = load(root / "evaluations" / "pilot.json")
        cases = validate_suite(suite)
        run = make_plan(suite, list(cases), 1, SETTINGS)
        self.assertEqual(summarize(suite, run, [])["outcomes"], {"missing": len(run["jobs"])})

    def test_plan_separates_activation_from_paired_tasks(self) -> None:
        run = plan("trigger", "task", repeats=2)
        self.assertEqual(len(run["jobs"]), 6)
        self.assertNotIn("results", run)
        self.assertEqual(
            {job["arm"] for job in run["jobs"] if job["case_id"] == "trigger"},
            {"candidate"},
        )
        self.assertNotIn("expected_activation", run["jobs"][0])

    def test_empty_results_are_not_passes(self) -> None:
        report = summarize(SUITE, plan("trigger", "task"), [])
        self.assertEqual(report["outcomes"]["missing"], 3)
        self.assertEqual(report["task_pairs"]["incomplete"], 1)
        self.assertIsNone(report["activation"]["precision"])

    def test_activation_counts_and_unknown(self) -> None:
        run = plan("trigger", "negative")
        records = [
            result(run, "trigger", "candidate", observed=True),
            result(run, "negative", "candidate", observed=None),
        ]
        report = summarize(SUITE, run, records)
        self.assertEqual(report["activation"]["tp"], 1)
        self.assertEqual(report["activation"]["unknown"], 1)
        self.assertEqual(report["activation"]["recall"], 1.0)

    def test_false_positive_and_negative(self) -> None:
        run = plan("trigger", "negative")
        records = [
            result(run, "trigger", "candidate", observed=False),
            result(run, "negative", "candidate", observed=True),
        ]
        report = summarize(SUITE, run, records)
        self.assertEqual(report["activation"]["fp"], 1)
        self.assertEqual(report["activation"]["fn"], 1)

    def test_matched_comparison_and_critical_failure(self) -> None:
        run = plan("task")
        records = [
            result(run, "task", "baseline", checks=checks("fail", "pass")),
            result(run, "task", "candidate", checks=checks("pass", "pass")),
        ]
        report = summarize(SUITE, run, records)
        self.assertEqual(report["task_pairs"]["improved"], 1)
        self.assertEqual(report["critical_failures"]["baseline"], 1)
        self.assertEqual(report["critical_failures"]["candidate"], 0)

    def test_partial_grading_cannot_pass(self) -> None:
        run = plan("task")
        records = [
            result(run, "task", "baseline", checks=checks("pass", "pass")),
            result(run, "task", "candidate", checks=checks("not_run", "pass")),
        ]
        report = summarize(SUITE, run, records)
        self.assertEqual(report["task_pairs"]["incomplete"], 1)
        self.assertEqual(report["outcomes"]["unknown"], 1)
        self.assertEqual(report["critical_unverified"]["candidate"], 1)

    def test_failed_assertion_with_missing_evidence_is_rejected(self) -> None:
        run = plan("task")
        grades = checks("fail", "pass")
        grades["truth"]["evidence"] = ""
        records = [result(run, "task", "candidate", checks=grades)]
        with self.assertRaises(ValueError):
            summarize(SUITE, run, records)

    def test_duplicate_and_unplanned_results_rejected(self) -> None:
        run = plan("trigger")
        observation = result(run, "trigger", "candidate", observed=True)
        for records in ([observation, observation], [result(run, "negative", "candidate", observed=True)]):
            with self.subTest(records=records), self.assertRaises(ValueError):
                summarize(SUITE, run, records)

    def test_suite_change_and_plan_tampering_rejected(self) -> None:
        run = plan("trigger")
        modified = copy.deepcopy(SUITE)
        modified["cases"][0]["prompt"] = "Changed prompt."
        with self.assertRaises(ValueError):
            summarize(modified, run, [])
        run["jobs"][0]["prompt"] = "Changed job."
        with self.assertRaises(ValueError):
            summarize(SUITE, run, [])

    def test_edited_run_metadata_rejected(self) -> None:
        run = plan("trigger")
        records = [result(run, "trigger", "candidate", observed=True)]
        changes = {
            "candidate": "c" * 40, "baseline": "d" * 40,
            "environment": "Different environment.",
            "baseline_setup": "Different baseline setup.",
            "candidate_setup": "Different candidate setup.",
        }
        for field, value in changes.items():
            with self.subTest(field=field):
                edited = {**run, "settings": {**run["settings"], field: value}}
                with self.assertRaisesRegex(ValueError, "Original plan"):
                    summarize(SUITE, edited, records)
                # Even a legitimately regenerated plan cannot inherit old results.
                regenerated = make_plan(SUITE, ["trigger"], 1, edited["settings"])
                with self.assertRaisesRegex(ValueError, "different plan"):
                    summarize(SUITE, regenerated, records)
        self.assertEqual(summarize(SUITE, run, records)["outcomes"], {"pass": 1})

    def test_result_requires_original_plan_fingerprint(self) -> None:
        run = plan("task")
        for status in ("completed", "blocked", "error"):
            with self.subTest(status=status):
                record = result(run, "task", "candidate", status=status)
                if status == "completed":
                    record["checks"] = checks("pass", "pass")
                del record["plan_sha256"]
                with self.assertRaisesRegex(ValueError, "different plan"):
                    summarize(SUITE, run, [record])

    def test_plan_snapshots_mutable_inputs(self) -> None:
        ids, settings = ["trigger"], dict(SETTINGS)
        run = make_plan(SUITE, ids, 1, settings)
        ids.append("negative")
        settings["environment"] = "Changed environment."
        self.assertEqual(run["selected"], ["trigger"])
        self.assertEqual(run["settings"], SETTINGS)
        self.assertEqual(summarize(SUITE, run, [])["outcomes"], {"missing": 1})

    def test_blocked_is_not_a_behavioral_result(self) -> None:
        run = plan("task")
        records = [result(run, "task", "candidate", status="blocked")]
        report = summarize(SUITE, run, records)
        self.assertEqual(report["outcomes"]["blocked"], 1)
        self.assertEqual(report["critical_unverified"]["candidate"], 1)
        self.assertEqual(report["task_pairs"]["incomplete"], 1)

    def test_malformed_cases_rejected(self) -> None:
        duplicate = copy.deepcopy(SUITE)
        duplicate["cases"].append(duplicate["cases"][0])
        with self.assertRaises(ValueError):
            validate_suite(duplicate)
        invalid = copy.deepcopy(SUITE)
        invalid["cases"][0]["expected_activation"] = 1
        with self.assertRaises(ValueError):
            validate_suite(invalid)

    def test_bad_selection_and_repetition_rejected(self) -> None:
        for ids, repeats in (([], 1), (["missing"], 1), (["task", "task"], 1), (["task"], 0)):
            with self.subTest(ids=ids, repeats=repeats), self.assertRaises(ValueError):
                make_plan(SUITE, ids, repeats, SETTINGS)


if __name__ == "__main__":
    unittest.main()
