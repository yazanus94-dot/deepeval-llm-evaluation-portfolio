"""Hallucination evaluation using DeepEval HallucinationMetric (LLM-as-a-judge)."""

from __future__ import annotations

import os

import pytest

from deepeval import assert_test
from deepeval.metrics import HallucinationMetric

from evaluations.support_cases import load_llm_test_cases

LIVE = os.environ.get("DEEPEVAL_RUN_LIVE", "").strip().lower() in {"1", "true", "yes", "on"}


@pytest.mark.skipif(not LIVE, reason="Live LLM-as-a-judge evaluation disabled (set DEEPEVAL_RUN_LIVE=1 to enable)")
@pytest.mark.parametrize(
    "test_case",
    load_llm_test_cases(),
    ids=lambda test_case: test_case.metadata.get("case_id") or test_case.name or test_case.input[:24],
)
def test_hallucination(test_case) -> None:
    """Check whether the actual answer contains claims unsupported by context."""
    hallucination_metric = HallucinationMetric(
        threshold=0.7,
        include_reason=True,
        strict_mode=True,
        context=list(test_case.context or test_case.retrieval_context or []),
        model=os.environ.get("DEEPEVAL_JUDGE_MODEL", "gpt-4o-mini"),
    )
    assert_test(test_case, [hallucination_metric])
