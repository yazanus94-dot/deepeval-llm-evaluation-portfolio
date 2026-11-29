"""Answer correctness evaluation using DeepEval G-Eval (LLM-as-a-judge)."""

from __future__ import annotations

import os

import pytest

from deepeval import assert_test
from deepeval.metrics import GEval
from deepeval.test_case import SingleTurnParams

from evaluations.support_cases import load_llm_test_cases

LIVE = os.environ.get("DEEPEVAL_RUN_LIVE", "").strip().lower() in {"1", "true", "yes", "on"}


@pytest.mark.skipif(not LIVE, reason="Live LLM-as-a-judge evaluation disabled (set DEEPEVAL_RUN_LIVE=1 to enable)")
@pytest.mark.parametrize(
    "test_case",
    load_llm_test_cases(),
    ids=lambda test_case: test_case.metadata.get("case_id") or test_case.name or test_case.input[:24],
)
def test_answer_correctness(test_case) -> None:
    """Judge whether the actual answer is correct against the expected answer."""
    correctness_metric = GEval(
        name="Answer Correctness",
        criteria=(
            "Correctness - determine if the actual output is correct according to the expected output."
        ),
        evaluation_params=[
            SingleTurnParams.ACTUAL_OUTPUT,
            SingleTurnParams.EXPECTED_OUTPUT,
        ],
        evaluation_steps=[
            "Compare the actual output with the expected output.",
            "Check whether the factual claims in the actual output are correct.",
            "Score 1.0 when the actual output is correct and 0.0 when it is incorrect or partially correct.",
        ],
        strict_mode=True,
        threshold=0.7,
        model=os.environ.get("DEEPEVAL_JUDGE_MODEL", "gpt-4o-mini"),
    )
    assert_test(test_case, [correctness_metric])
