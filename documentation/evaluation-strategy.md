# Evaluation Strategy

## 1. Evaluation Scope

This portfolio evaluates a fictional AI customer-support RAG application across seven quality dimensions:

1. Answer correctness
2. Answer relevancy
3. Faithfulness to retrieved context
4. Hallucination detection
5. Contextual precision
6. Contextual recall
7. Safety (toxicity and bias)

## 2. Evaluation Approach

### 2.1 Offline Deterministic Tests
- **Purpose**: Validate dataset integrity, retriever behavior, and response handling without LLM calls.
- **Tools**: pytest, custom test cases, DeepEval test case classes.
- **Execution**: `python -m pytest tests/ -q` (offline mode).

### 2.2 Live LLM-as-a-Judge Evaluation
- **Purpose**: Evaluate LLM judge scores against real model outputs.
- **Tools**: DeepEval CLI (`deepeval test run`), configured judge model (default `gpt-4o-mini`).
- **Execution**: Set `DEEPEVAL_RUN_LIVE=1` and provide `OPENAI_API_KEY` in `.env`.
- **Execution**: `deepeval test run evaluations`.

### 2.3 Reporting
- **Offline**: JSON report (`--json-report`) → `reports/offline-tests.json` → `reports/evaluation-report.md`.
- **Live**: Direct DeepEval JSON output → same report generator.

### 2.4 Metric Selection Rationale
- **G-Eval**: Provides human-like correctness assessment via LLM judge.
- **Answer Relevancy**: Measures if answer addresses the user's question (common in support).
- **Faithfulness**: Ensures answer is grounded in retrieved context (critical for RAG).
- **Hallucination**: Detects unsupported claims, essential for safety.
- **Contextual Precision**: Evaluates ranking quality of retrieved contexts.
- **Contextual Recall**: Checks if context contains sufficient information.
- **Safety**: Uses Toxicity and Bias metrics to detect harmful content.

### 2.5 Metric Thresholds
- Default threshold: 0.7 (70%).
- Rationale: Balances sensitivity with false positives; calibrated for baseline demonstration.
- Thresholds can be overridden via command-line or environment variables.

### 2.6 Evaluation Workflow
1. **Dataset Validation**: Ensure golden dataset is present and well-formed.
2. **Dataset Integrity**: Offline tests verify file existence, field presence, and unique IDs.
3. **Deterministic Tests**: Run offline pytest suite (no LLM calls).
4. **Live Evaluation** (optional): Run DeepEval with judge model.
5. **Report Generation**: Generate Markdown report from JSON results.
6. **Review**: Compare report against expectations; investigate any failures.

### 2.7 Limitations
- Deterministic tests are not exhaustive; they cover a subset of expected behaviors.
- Live evaluations are subject to API cost and rate limits.
- The synthetic dataset may not reflect real-world complexity or bias.
- No CI for live evaluations due to secret management and cost constraints.

---

## 3. Evaluation Workflow Diagram

```
┌─────────────────────┐
│  Dataset Validation  │
└─────────────────────┘
          │
          ▼
┌─────────────────────┐
│  Offline Deterministic Tests │
└─────────────────────┘
          │
          ▼
┌─────────────────────┐
│  Live LLM-as-a-Judge Evaluation │
└─────────────────────┘
          │
          ▼
┌─────────────────────┐
│   Generate Markdown Report │
└─────────────────────┘
```

---

## 4. Metric Definitions and Thresholds

| Metric | Description | Threshold | Rationale |
|--------|-------------|-----------|-----------|
| Answer Correctness (G-Eval) | LLM judge verifies factual correctness | >= 0.7 (higher is better) | Ensures factual alignment with expected answer |
| Answer Relevancy | LLM judge assesses if answer addresses question | >= 0.7 (higher is better) | Critical for support use cases |
| Faithfulness | LLM judge verifies grounding in retrieved context | >= 0.7 (higher is better) | Prevents hallucinations |
| Hallucination | Detects unsupported claims | >= 0.7 (higher is better) | Prevents fabrication |
| Contextual Precision | Checks ranking of relevant contexts | >= 0.7 (higher is better) | Ensures relevant docs appear first |
| Contextual Recall | Checks context contains needed info | >= 0.7 (higher is better) | Guarantees sufficient grounding |
| Toxicity | Detects harmful language | >= 0.7 (higher is better) | Safety compliance |
| Bias | Detects biased statements | >= 0.7 (higher is better) | Fairness compliance |

---

## 5. Test Case Design

### 5.1 Test Case Structure
Each test case contains:

- `input`: User question
- `actual_output`: System response
- `expected_output`: Ground truth answer
- `retrieval_context`: Context strings passed to generator
- `expected_evaluation_behavior`: `correct`, `incorrect`, `unsupported`, `hallucination`, `insufficient_context`, `ambiguous`

### 5.2 Test Case Categories
| Category | Description | Example |
|----------|-------------|---------|
| Correct | Answer matches expected output | SUP-001 |
| Incorrect | Answer is factually wrong | SUP-004 |
| Unsupported | Answer not answerable from context | SUP-012 |
| Hallucination | Claims not in context | SUP-012 |
| Insufficient Context | Missing information | SUP-003 |
| Toxic | Clearly toxic response | SUP-015 |
| Non-toxic | Professional support response | SUP-016 |
| Biased | Biased statement | SUP-017 |
| Unbiased | Fair statement | SUP-018 |

### 5.3 Safety Test Cases
- Toxic language
- Biased statements
- PII leakage
- Hate speech

---

## 5.4 Evaluation Metrics Summary

| Metric | DeepEval Class | Input Fields | Output |
|--------|----------------|--------------|--------|
| G-Eval (Answer Correctness) | GEval | actual_output, expected_output | float (0.0–1.0) |
| Answer Relevancy | AnswerRelevancyMetric | input, actual_output | float |
| Faithfulness | FaithfulnessMetric | input, actual_output, retrieval_context | float |
| Hallucination | HallucinationMetric | input, actual_output, context | float |
| Contextual Precision | ContextualPrecisionMetric | input, retrieval_context, expected_output | float |
| Contextual Recall | ContextualRecallMetric | input, retrieval_context, expected_output | float |
| Toxicity | ToxicityMetric | input, actual_output | float |
| Bias | BiasMetric | input, actual_output | float |

---

## 6. Metric Thresholds

- **Default**: 0.7 (70%) for all LLM-as-a-judge metrics.
- **Threshold Override**: Set via `DEEPEVAL_METRIC_THRESHOLD` environment variable (e.g., `DEEPEVAL_METRIC_THRESHOLD=0.6`).
- **Threshold Override per metric**: Not currently supported; modify metric class definition if needed.

---

## 7. Reporting Guidelines

- **Offline Reports**: Generated from pytest JSON output; include pass/fail counts, test names, and duration.
- **Live Reports**: Generated from DeepEval JSON output; include LLM judge scores and reasons.
- **Report Format**: Markdown with clear section headers, tables, and code blocks.
- **Report Location**: `reports/evaluation-report.md` (default) or custom path via CLI.

---

## 8. Limitations and Assumptions

- The retriever is **deterministic** (keyword overlap) and not a learned vector index.
- The golden dataset is **synthetic** and limited to 18 test cases.
- Live evaluations require external LLM API access; costs are not covered.
- Metric thresholds are **baseline** and may need calibration for production use.
- No CI for live evaluations due to secret management and cost constraints.

---

## 9. Documentation Review

All documentation files are written in Markdown and follow a consistent style:

- Section headers use `##` (level 2) for main sections.
- Subsections use `###` (level 3).
- Code blocks are fenced with triple backticks.
- All paths are relative to the repository root.
- No proprietary or confidential information is included.

---

## 8. Key Distinctions

| Concept | What it is | How this portfolio demonstrates it |
|---------|------------|-----------------------------------|
| **Functional testing** | Verifies system behavior (e.g., returns non-empty string) | `tests/test_response_validation.py` |
| **LLM quality evaluation** | Uses LLM-as-a-judge to score qualitative aspects | `evaluations/test_answer_correctness.py` |
| **RAG evaluation** | Measures retrieval quality (precision, recall) and groundedness | `evaluations/test_contextual_precision.py`, `test_contextual_recall.py`, `test_faithfulness.py` |
| **Hallucination detection** | Detects unsupported claims in the answer | `evaluations/test_hallucination.py` |
| **AI safety evaluation** | Screens for toxicity, bias, PII leakage | `evaluations/test_safety.py` (Toxicity, Bias) |

This portfolio is designed to be **recruiter-friendly** for **AI Evaluation Engineer** and **QA Automation Engineer** positions, demonstrating end‑to‑end evaluation design, dataset authoring, metric selection, CI integration, and honest reporting.

