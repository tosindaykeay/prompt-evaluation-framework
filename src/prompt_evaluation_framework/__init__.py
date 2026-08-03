from __future__ import annotations

import argparse, json
from pathlib import Path

def check(case: dict) -> dict:
    assertion, actual, expected = case["assertion"], case["actual"], case["expected"]
    if assertion == "exact": passed = actual == expected
    elif assertion == "contains": passed = expected in actual
    elif assertion == "json_keys":
        try: passed = set(expected).issubset(json.loads(actual))
        except json.JSONDecodeError: passed = False
    else: raise ValueError(f"unsupported assertion: {assertion}")
    return {"id": case["id"], "assertion": assertion, "passed": passed, "actual": actual, "expected": expected}
def evaluate(cases: list[dict]) -> dict:
    results = [check(c) for c in cases]; return {"count": len(results), "passed": sum(r["passed"] for r in results), "pass_rate": sum(r["passed"] for r in results)/len(results) if results else 0.0, "results": results}
def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("input"); parser.add_argument("--output", default="prompt-report.json"); args = parser.parse_args(argv)
    cases = [json.loads(x) for x in Path(args.input).read_text().splitlines() if x.strip()]; Path(args.output).write_text(json.dumps(evaluate(cases), indent=2))
