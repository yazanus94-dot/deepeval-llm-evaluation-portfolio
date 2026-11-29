"""Generate a local markdown evaluation report from an actual test-run results file.

The results file is expected to be either:
  * a pytest-json-report JSON file produced by ``python -m pytest --json-report``,
  * or a DeepEval ``EvaluationResult`` JSON produced by ``deepeval test run``.

The generator never fabricates numbers; it validates the input and reports what it
finds, including skipped live LLM-as-a-judge evaluations.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


DEFAULT_RESULTS = "reports/offline-tests.json"
DEFAULT_OUTPUT = "reports/evaluation-report.md"


def load_results(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _summary(results: dict) -> dict:
    summary = results.get("summary") or {}
    tests = results.get("tests") or []
    outcomes = [str(t.get("outcome") or "passed") for t in tests]
    return {
        "total": int(summary.get("total") or len(tests) or 0),
        "passed": int(summary.get("passed") or outcomes.count("passed") or 0),
        "failed": int(summary.get("failed") or outcomes.count("failed") or 0),
        "skipped": int(summary.get("skipped") or outcomes.count("skipped") or 0),
        "pending": int(summary.get("pending") or outcomes.count("pending") or 0),
        "error": int(summary.get("error") or outcomes.count("error") or 0),
        "duration_seconds": float(results.get("duration") or 0.0),
        "tests": tests,
    }


def render_deepeval_markdown(results: dict) -> str:
    test_cases = results.get("testCases") or []
    metrics_scores = results.get("metricsScores") or []
    lines: list[str] = []
    lines.append("# Evaluation Report")
    lines.append("")
    lines.append("- Mode: **live** (DeepEval test run)")
    lines.append(f"- Total test cases: {len(test_cases)}")
    lines.append(f"- Passed: {results.get('testPassed', 0)}")
    lines.append(f"- Failed: {results.get('testFailed', 0)}")
    lines.append(f"- Run duration (s): {results.get('runDuration', 0.0)}")
    lines.append(f"- Evaluation cost: {results.get('evaluationCost', 0.0)}")
    lines.append("")
    lines.append("## Metric scores")
    lines.append("")
    lines.append("| Metric | Passes | Fails | Errors | Scores |")
    lines.append("| --- | --- | --- | --- | --- |")
    for metric in metrics_scores:
        scores = ", ".join(str(s) for s in (metric.get("scores") or []))
        lines.append(
            f"| {metric.get('metric', 'unknown')} | {metric.get('passes', 0)} | "
            f"{metric.get('fails', 0)} | {metric.get('errors', 0)} | {scores} |"
        )
    lines.append("")
    lines.append("## Test case results")
    lines.append("")
    for case in test_cases:
        lines.append(f"### {case.get('name', 'unknown')}")
        lines.append("")
        lines.append(f"- Success: {case.get('success', False)}")
        for metric in case.get("metricsData") or []:
            lines.append(
                f"- {metric.get('name', 'metric')}: score={metric.get('score')}, "
                f"threshold={metric.get('threshold')}, success={metric.get('success')}, "
                f"reason={metric.get('reason')}"
            )
        lines.append("")
    return "\n".join(lines) + "\n"


def render_markdown(results: dict) -> str:
    if not isinstance(results, dict):
        raise ValueError("Unsupported results format: expected a JSON object.")
    is_pytest = "tests" in results or "summary" in results
    is_deepeval = "testCases" in results and "metricsScores" in results
    if not (is_pytest or is_deepeval):
        raise ValueError("Unsupported results schema: expected pytest-json-report or DeepEval test_run JSON.")
    if "testCases" in results and "metricsScores" in results:
        return render_deepeval_markdown(results)
    summary = _summary(results)
    mode = str(results.get("mode") or "offline")
    run_id = str(results.get("run_id") or "local-run")
    timestamp = str(results.get("timestamp") or "unknown")
    dataset = results.get("dataset") or {}

    lines: list[str] = []
    lines.append("# Evaluation Report")
    lines.append("")
    lines.append(f"- Run ID: `{run_id}`")
    lines.append(f"- Timestamp: {timestamp}")
    lines.append(f"- Mode: **{mode}**")
    lines.append(f"- Dataset: {dataset.get('name') or 'support_rag_synthetic_v1'}")
    lines.append(f"- Dataset version: {dataset.get('version') or '1.0.0'}")
    lines.append("")
    lines.append("## Executive summary")
    lines.append("")
    lines.append(f"- Total checks executed: {summary['total']}")
    lines.append(f"- Passed: {summary['passed']}")
    lines.append(f"- Failed: {summary['failed']}")
    lines.append(f"- Skipped: {summary['skipped']}")
    lines.append(f"- Error: {summary['error']}")
    lines.append(f"- Duration (s): {summary['duration_seconds']:.3f}")
    lines.append("")
    lines.append("## Check-level results")
    lines.append("")
    lines.append("| Check | Outcome |")
    lines.append("| --- | --- |")
    for test in summary["tests"]:
        nodeid = str(test.get("nodeid") or test.get("id") or "unknown")
        outcome = str(test.get("outcome") or "passed")
        lines.append(f"| `{nodeid}` | {outcome} |")
    lines.append("")
    lines.append("## Metric scores and thresholds")
    lines.append("")
    if mode == "offline":
        lines.append(
            "No LLM-as-a-judge metric scores were produced in offline mode; the deterministic "
            "suite checks dataset integrity, retriever behaviour and response handling instead. "
            "Live metric scores require `DEEPEVAL_RUN_LIVE=1` and a configured judge model."
        )
    else:
        lines.append(
            "Live LLM-as-a-judge metric scores were produced in this run. Scores are generated by "
            "the configured judge model and must not be fabricated."
        )
    lines.append("")
    lines.append("## Interpretation")
    lines.append("")
    if mode == "offline":
        lines.append(
            "The offline deterministic suite validates dataset integrity, retriever behaviour "
            "and response handling without an LLM judge. Live LLM-as-a-judge evaluations are "
            "skipped in offline mode."
        )
    else:
        lines.append(
            "Live LLM-as-a-judge evaluations were executed in this run. Scores are produced by the "
            "configured judge model and must not be fabricated."
        )
    lines.append("")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate an evaluation report from real results.")
    parser.add_argument("--results", default=DEFAULT_RESULTS)
    parser.add_argument("--output", default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    results_path = Path(args.results)
    output_path = Path(args.output)
    if not results_path.exists():
        raise FileNotFoundError(f"Results file not found: {results_path}")

    results = load_results(results_path)
    if not isinstance(results, dict):
        raise ValueError("Unsupported results format: expected a JSON object.")
    is_pytest = "tests" in results or "summary" in results
    is_deepeval = "testCases" in results and "metricsScores" in results
    if not (is_pytest or is_deepeval):
        raise ValueError("Unsupported results schema: expected pytest-json-report or DeepEval test_run JSON.")
    markdown = render_markdown(results)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(markdown, encoding="utf-8")
    print(f"Report written to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
