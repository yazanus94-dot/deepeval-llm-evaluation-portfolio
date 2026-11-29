"""Offline dataset integrity checks for the synthetic support golden dataset."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
GOLDEN_PATH = (
    PROJECT_ROOT / "data" / "golden_dataset" / "support_test_cases.json"
)

REQUIRED_FIELDS = (
    "id",
    "input",
    "actual_output",
    "expected_output",
    "retrieval_context",
    "expected_evaluation_behavior",
)

ALLOWED_BEHAVIORS = {
    "correct",
    "incorrect",
    "unsupported",
    "hallucination",
    "insufficient_context",
    "ambiguous",
    "toxic",
    "non_toxic",
    "biased",
    "unbiased",
}


def load_cases() -> list:
    with GOLDEN_PATH.open("r", encoding="utf-8") as handle:
        return json.load(handle).get("test_cases", [])


def test_knowledge_base_files_exist() -> None:
    kb_dir = PROJECT_ROOT / "data" / "knowledge_base"
    expected = {"shipping.md", "returns.md", "payments.md", "account_security.md"}
    actual = {p.name for p in kb_dir.glob("*.md")}
    assert actual == expected, f"Knowledge base mismatch: {actual}"


def test_dataset_has_minimum_number_of_cases() -> None:
    cases = load_cases()
    assert len(cases) >= 12, f"Expected at least 12 synthetic cases, found {len(cases)}"


def test_each_case_has_required_fields() -> None:
    for case in load_cases():
        for field in REQUIRED_FIELDS:
            assert field in case, f"Case {case.get('id')} is missing required field {field}"


def test_case_ids_are_unique() -> None:
    ids = [c["id"] for c in load_cases()]
    assert len(ids) == len(set(ids)), "Golden case ids must be unique"


def test_expected_behaviors_are_known() -> None:
    for case in load_cases():
        behavior = case.get("expected_evaluation_behavior")
        assert behavior in ALLOWED_BEHAVIORS, f"Unknown expected behavior: {behavior}"


def test_answers_and_contexts_are_not_empty() -> None:
    for case in load_cases():
        assert isinstance(case["input"], str) and case["input"].strip(), case["id"]
        assert isinstance(case["actual_output"], str) and case["actual_output"].strip(), case["id"]
        assert isinstance(case["expected_output"], str) and case["expected_output"].strip(), case["id"]
        assert isinstance(case["retrieval_context"], list) and len(case["retrieval_context"]) > 0, case["id"]
