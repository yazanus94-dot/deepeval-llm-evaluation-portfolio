"""Shared helpers for loading the original synthetic support golden dataset."""

from __future__ import annotations

import json
from pathlib import Path
from typing import List

from deepeval.test_case import LLMTestCase

GOLDEN_DATASET_PATH = (
    Path(__file__).resolve().parent.parent / "data" / "golden_dataset" / "support_test_cases.json"
)


def load_golden_dataset() -> dict:
    """Load the synthetic golden dataset document."""
    with GOLDEN_DATASET_PATH.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def load_llm_test_cases() -> List[LLMTestCase]:
    """Convert the synthetic golden dataset entries into DeepEval LLM test cases."""
    dataset = load_golden_dataset()
    cases: List[LLMTestCase] = []
    for entry in dataset.get("test_cases", []):
        retrieval_context = list(entry.get("retrieval_context") or [])
        cases.append(
            LLMTestCase(
                input=entry.get("input") or "",
                actual_output=entry.get("actual_output") or "",
                expected_output=entry.get("expected_output") or "",
                context=[str(c) for c in retrieval_context],
                retrieval_context=[str(c) for c in retrieval_context],
                metadata={"case_id": entry.get("id", ""), "expected_evaluation_behavior": entry.get("expected_evaluation_behavior", "")},
            )
        )
    return cases


# Backwards-compatible alias used by earlier evaluation modules.
load_test_cases = load_llm_test_cases