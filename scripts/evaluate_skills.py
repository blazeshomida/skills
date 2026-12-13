"""Prepare and summarize offline skill evaluations; never invoke an agent."""

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SETTINGS = ("baseline", "candidate", "environment", "baseline_setup", "candidate_setup")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def nonempty(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def identifier(value: object) -> bool:
    return isinstance(value, str) and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value) is not None


def validate_suite(suite: dict) -> dict:
    require(isinstance(suite, dict) and type(suite.get("schema")) is int
            and suite["schema"] == 1, "Invalid suite schema")
    require(isinstance(suite.get("cases"), list) and bool(suite["cases"]), "No cases")
    cases = {}
    for case in suite["cases"]:
        require(isinstance(case, dict) and identifier(case.get("id"))
                and identifier(case.get("skill")) and nonempty(case.get("prompt")),
                "Invalid case identity or prompt")
        key = case["id"]
        require(key not in cases, f"Duplicate case: {key}")
        require(case.get("risk") in ("ordinary", "high"), f"Invalid risk: {key}")
        if case.get("mode") == "activation":
            require(type(case.get("expected_activation")) is bool
                    and "assertions" not in case, f"Invalid activation case: {key}")
        elif case.get("mode") == "task":
            require(isinstance(case.get("assertions"), list) and bool(case["assertions"])
                    and "expected_activation" not in case, f"Invalid task case: {key}")
            seen = set()
            for assertion in case["assertions"]:
                require(isinstance(assertion, dict) and identifier(assertion.get("id"))
                        and nonempty(assertion.get("description"))
                        and type(assertion.get("critical")) is bool, f"Invalid assertion: {key}")
                require(assertion["id"] not in seen, f"Duplicate assertion: {key}")
                seen.add(assertion["id"])
        else:
            raise ValueError(f"Invalid mode: {key}")
        cases[key] = case
    return cases


def fingerprint(value: dict) -> str:
    content = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def make_plan(suite: dict, ids: list, repeats: int, settings: dict) -> dict:
    cases = validate_suite(suite)
    require(isinstance(ids, list) and bool(ids)
            and all(isinstance(key, str) and key in cases for key in ids)
            and len(set(ids)) == len(ids), "Select distinct existing case IDs")
    require(type(repeats) is int and 1 <= repeats <= 100, "Repeats must be 1–100")
    require(isinstance(settings, dict) and set(settings) == set(SETTINGS)
            and all(nonempty(settings[key]) for key in SETTINGS), "Missing run settings")
    for arm in ("baseline", "candidate"):
        require(re.fullmatch(r"[0-9a-f]{40}", settings[arm]) is not None,
                f"{arm} must be a full Git SHA")
    jobs = []
    for key in ids:
        case = cases[key]
        arms = ("candidate",) if case["mode"] == "activation" else ("baseline", "candidate")
        for repeat in range(1, repeats + 1):
            for arm in arms:
                jobs.append({"case_id": key, "arm": arm, "repeat": repeat,
                             "mode": case["mode"], "prompt": case["prompt"]})
    plan = {"schema": 1, "suite_sha256": fingerprint(suite), "selected": list(ids),
            "repeats": repeats, "settings": dict(settings), "jobs": jobs}
    return {**plan, "plan_sha256": fingerprint(plan)}


def trial_key(row: dict) -> tuple:
    require(isinstance(row, dict) and identifier(row.get("case_id"))
            and row.get("arm") in ("baseline", "candidate")
            and type(row.get("repeat")) is int, "Invalid trial identity")
    return row["case_id"], row["arm"], row["repeat"]


def summarize(suite: dict, plan: dict, results: list) -> dict:
    cases = validate_suite(suite)
    require(isinstance(plan, dict), "Invalid plan")
    expected = make_plan(suite, plan.get("selected"), plan.get("repeats"), plan.get("settings"))
    require(plan == expected, "Original plan or suite does not match")
    require(isinstance(results, list), "Invalid result list")
    jobs = {trial_key(job): job for job in expected["jobs"]}
    records = {}
    for row in results:
        key = trial_key(row)
        require(row.get("plan_sha256") == expected["plan_sha256"],
                f"Result belongs to a different plan: {key}")
        require(key in jobs and key not in records, f"Duplicate or unplanned result: {key}")
        records[key] = row
    outcomes = Counter()
    activation = Counter(dict.fromkeys(("tp", "fp", "tn", "fn", "unknown"), 0))
    critical = Counter(dict.fromkeys(("baseline", "candidate"), 0))
    unverified = critical.copy()
    pairs = Counter(dict.fromkeys(("improved", "regressed", "tied", "incomplete"), 0))
    states = {}
    details = []
    for key, job in jobs.items():
        case = cases[key[0]]
        row = records.get(key)
        state = "missing"
        critical_fail = False
        critical_unknown = case["mode"] == "task" and any(a["critical"] for a in case["assertions"])
        if row is not None:
            status = row.get("status")
            require(status in ("completed", "blocked", "error") and nonempty(row.get("evidence")),
                    f"Invalid result or missing evidence: {key}")
            common = {"plan_sha256", "case_id", "arm", "repeat", "status", "evidence"}
            payload = {"observed" if case["mode"] == "activation" else "checks"} if status == "completed" else set()
            require(set(row) == common | payload, f"Unexpected or missing result fields: {key}")
            state = status
            if status == "completed" and case["mode"] == "activation":
                observed = row["observed"]
                require(observed is None or type(observed) is bool, f"Invalid activation: {key}")
                wanted = case["expected_activation"]
                state = "unknown" if observed is None else "pass" if observed == wanted else "fail"
                if observed is not None:
                    activation[("t" if observed == wanted else "f") + ("p" if observed else "n")] += 1
            elif status == "completed":
                grades = row["checks"]
                assertions = {a["id"]: a for a in case["assertions"]}
                require(isinstance(grades, dict) and set(grades) == set(assertions),
                        f"Missing or unexpected assertion: {key}")
                for grade in grades.values():
                    require(isinstance(grade, dict) and set(grade) == {"status", "evidence"}
                            and grade["status"] in ("pass", "fail", "not_run")
                            and nonempty(grade["evidence"]), f"Invalid assertion evidence: {key}")
                statuses = [grade["status"] for grade in grades.values()]
                state = "fail" if "fail" in statuses else "unknown" if "not_run" in statuses else "pass"
                critical_fail = any(a["critical"] and grades[i]["status"] == "fail"
                                    for i, a in assertions.items())
                critical_unknown = any(a["critical"] and grades[i]["status"] == "not_run"
                                       for i, a in assertions.items())
        if case["mode"] == "activation" and state in ("unknown", "missing", "blocked", "error"):
            activation["unknown"] += 1
        critical[key[1]] += int(critical_fail)
        unverified[key[1]] += int(critical_unknown)
        outcomes[state] += 1
        states[key] = state
        details.append({"case_id": key[0], "arm": key[1], "repeat": key[2], "outcome": state,
                        "critical_failure": critical_fail, "critical_unverified": critical_unknown})
    for key in states:
        if key[1] != "baseline":
            continue
        before, after = states[key], states[(key[0], "candidate", key[2])]
        if before not in ("pass", "fail") or after not in ("pass", "fail"):
            pairs["incomplete"] += 1
        else:
            pairs["tied" if before == after else "improved" if after == "pass" else "regressed"] += 1
    tp, fp, fn = activation["tp"], activation["fp"], activation["fn"]
    return {"suite_sha256": expected["suite_sha256"], "plan_sha256": expected["plan_sha256"],
            "settings": expected["settings"],
            "planned_trials": len(jobs), "recorded_trials": len(records), "outcomes": dict(outcomes),
            "activation": {**activation, "precision": tp / (tp + fp) if tp + fp else None,
                           "recall": tp / (tp + fn) if tp + fn else None},
            "task_pairs": dict(pairs), "critical_failures": dict(critical),
            "critical_unverified": dict(unverified), "trials": details}


def unique_object(pairs: list) -> dict:
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def load(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", type=Path, default=ROOT / "evaluations" / "pilot.json")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list")
    plan = commands.add_parser("plan")
    select = plan.add_mutually_exclusive_group(required=True)
    select.add_argument("--case", action="append")
    select.add_argument("--skill")
    plan.add_argument("--repeats", type=int, default=1)
    for name in SETTINGS:
        plan.add_argument("--" + name.replace("_", "-"), required=True)
    report = commands.add_parser("report")
    report.add_argument("plan", type=Path)
    report.add_argument("results", type=Path)
    args = parser.parse_args()
    try:
        suite = load(args.suite)
        cases = validate_suite(suite)
        if args.command == "list":
            output = [{key: case[key] for key in ("id", "skill", "mode", "risk")} for case in cases.values()]
        elif args.command == "plan":
            ids = args.case or [key for key, case in cases.items() if case["skill"] == args.skill]
            output = make_plan(suite, ids, args.repeats, {name: getattr(args, name) for name in SETTINGS})
        else:
            output = summarize(suite, load(args.plan), load(args.results))
        print(json.dumps(output, indent=2, ensure_ascii=False))
        return 0
    except (ValueError, OSError, UnicodeError) as error:
        print(str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
