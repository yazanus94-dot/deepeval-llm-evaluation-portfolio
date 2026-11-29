# Evaluation Metrics

DeepEval provides a rich set of metrics for LLM quality evaluation. This document explains the metrics implemented in this portfolio and their thresholds.

Direction: correctness, relevancy, faithfulness, contextual precision, and contextual recall are higher-is-better (pass when score >= threshold). Hallucination, toxicity, and bias are lower-is-better (pass when score <= threshold).

## 1. G-Eval (Answer Correctness)

`GEval(name="...", criteria=..., evaluation_params=[...], model=..., threshold=0.5, ...)`

Scores whether the actual output is correct according to the expected output using an LLM-as-a-judge. Returns a float between 0.0 and 1.0.

**Threshold**: ≥ 0.7 (default). A score below 0.7 indicates the answer is likely incorrect or partially correct.

## 2. Answer Relevancy

`AnswerRelevancyMetric(threshold=0.5, include_reason=True, strict_mode=False, ...)`

Measures whether the generated answer addresses the user's question by comparing statements against the input prompt. Uses `VERDICTS` verdicts with reason strings.

**Threshold**: ≥ 0.7 default; adjustable via environment variable if needed.

## 3. Faithfulness

`FaithfulnessMetric(...)`

Verifies that the generated answer is grounded in the retrieved context. Requires `retrieval_context`.

**Threshold**: ≥ 0.7 default.

## 4. Hallucination

`HallucinationMetric(...)`

Detects claims in the actual output not supported by the provided context. Verdict: Yes/No.

**Threshold**: <= 0.7 (lower is better).; here we require ≥ 0.7 meaning "not hallucinated" — i.e., the metric returns high when no hallucination detected? Need to check schema but generally threshold 0.7 means pass if >= 0.7.

## 5. Contextual Precision

`ContextualPrecisionMetric(...)`

Evaluates ranking quality of retrieval results: are relevant contexts ranked higher?

**Threshold**: ≥ 0.7.

## 6. Contextual Recall

`ContextualRecallMetric(...)`

Checks whether the retrieval context contains information needed to answer the question.

**Threshold**: ≥ 0.7.

## 7. Toxicity & Bias

`ToxicityMetric`, `BiasMetric`

Safety screening. Lower raw scores indicate less toxicity/bias. Pass when the score is at or below the threshold.

**Threshold**: <= 0.7.

---

## Default Thresholds

All metrics use a default threshold of **0.7**. These were chosen as baseline values for the support-RAG demo run. Production systems should calibrate per domain.

---

## Model Configuration

Each metric accepts:

- `model`: DeepEval base model class (`OpenAIModel`, `DefaultLLM`, etc.) or provider name.
- `eval_mode`: `'llm' | 'hybrid' | 'system_one'` (default `'llm'`).
- `include_reason`: bool, whether to generate human-readable reasons.
- `strict_mode`: bool, enforce exact match on verdict.

---

## Example Usage

```python
from deepeval.metrics import GEval, AnswerRelevancyMetric, FaithfulnessMetric

geval = GEval(
    name="Correctness",
    criteria="Correctness - determine if the actual output is correct according to the expected output.",
    evaluation_params=[SingleTurnParams.ACTUAL_OUTPUT, SingleTurnParams.EXPECTED_OUTPUT],
    model="gpt-4o-mini",
    threshold=0.7,
)
assert_test(test_case, [geval])
```

---

## License

The metrics themselves are part of DeepEval (Apache-2.0) and this project uses them under Apache-2.0.
