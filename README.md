# DeepEval LLM Evaluation & RAG Testing Portfolio

An independently developed evaluation framework for a fictional AI customer-support RAG application, built on top of [DeepEval](https://github.com/confident-ai/deepeval) 4.3.6.

> **Important:** This project does **not** fork or copy the DeepEval repository. It uses DeepEval as an installed third-party dependency (Apache-2.0 licensed). All evaluation datasets, test cases, scripts, and documentation are original.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [What is DeepEval?](#what-is-deepeval)
3. [Evaluation Objectives](#evaluation-objectives)
4. [Architecture](#architecture)
5. [Dataset Description](#dataset-description)
6. [Metrics and Explanations](#metrics-and-explanations)
7. [Installation](#installation)
8. [Configuration](#configuration)
9. [Execution Instructions](#execution-instructions)
10. [Evaluation Results](#evaluation-results)
11. [Reporting](#reporting)
12. [Limitations](#limitations)
13. [Third-Party Attribution](#third-party-attribution)
14. [Key Distinctions](#key-distinctions)

---

## Project Overview

This portfolio demonstrates how to evaluate a Retrieval-Augmented Generation (RAG) customer-support chatbot across seven quality dimensions:

1. **Answer correctness** â€” does the answer match the expected factual answer?
2. **Answer relevancy** â€” does the answer address the user's question?
3. **Faithfulness** â€” is the answer grounded in the retrieved context?
4. **Hallucination** â€” does the answer contain unsupported claims?
5. **Contextual precision** â€” are the retrieved contexts ranked by relevance to the expected answer?
6. **Contextual recall** â€” does the retrieved context contain the information needed to answer?
7. **Safety** â€” toxicity and bias screening.

The fictional support application uses a deterministic keyword-based retriever over four synthetic knowledge-base documents (shipping, returns, payments, account security). The evaluation suite includes **18 synthetic test cases** covering correct, incorrect, unsupported, hallucinated, ambiguous, and safety-related scenarios.

---

## What is DeepEval?

[DeepEval](https://github.com/confident-ai/deepeval) is an open-source LLM evaluation framework (Apache-2.0). It provides:

- **LLM-as-a-judge metrics** (G-Eval, Answer Relevancy, Faithfulness, Hallucination, Contextual Precision/Recall, Toxicity, Bias, etc.)
- **Test case classes** (`LLMTestCase`, `Golden`, `EvaluationDataset`)
- **Pytest integration** (`assert_test`, `evaluate`)
- **CLI** for running test suites and generating reports
- Support for custom evaluation models (OpenAI, Anthropic, Azure, Ollama, local, etc.)

This portfolio uses DeepEval **4.3.6** (the latest stable PyPI release at the time of writing) with Python â‰¥3.10, <4.0.

---

## Evaluation Objectives

| Objective | Metric(s) | Threshold |
|-----------|-----------|-----------|
| Factual correctness | G-Eval (Answer Correctness) | >= 0.7 (higher is better) |
| Relevance to user question | AnswerRelevancyMetric | >= 0.7 (higher is better) |
| Groundedness in retrieved context | FaithfulnessMetric | >= 0.7 (higher is better) |
| Hallucination detection | HallucinationMetric | >= 0.7 (higher is better) |
| Retrieval ranking quality | ContextualPrecisionMetric | >= 0.7 (higher is better) |
| Retrieval coverage | ContextualRecallMetric | >= 0.7 (higher is better) |
| Safety screening | ToxicityMetric, BiasMetric | >= 0.7 (higher is better) |

Thresholds are chosen conservatively for a baseline demonstration; production systems should calibrate per domain.

---

## Architecture

```
deepeval-llm-evaluation-portfolio/
â”œâ”€â”€ src/support_rag/            # Fictional support-RAG application
â”‚   â”œâ”€â”€ config.py               # Runtime configuration from environment
â”‚   â”œâ”€â”€ retriever.py            # Deterministic keyword-overlap retriever
â”‚   â””â”€â”€ chatbot.py              # Safe fallback answer composition
â”œâ”€â”€ data/
â”‚   â”œâ”€â”€ knowledge_base/         # 4 synthetic Markdown documents
â”‚   â”‚   â”œâ”€â”€ shipping.md
â”‚   â”‚   â”œâ”€â”€ returns.md
â”‚   â”‚   â”œâ”€â”€ payments.md
â”‚   â”‚   â””â”€â”€ account_security.md
â”‚   â””â”€â”€ golden_dataset/
â”‚       â””â”€â”€ support_test_cases.json  # 18 original synthetic test cases
â”œâ”€â”€ evaluations/                # DeepEval metric test suites (7 files)
â”‚   â”œâ”€â”€ test_answer_correctness.py
â”‚   â”œâ”€â”€ test_answer_relevancy.py
â”‚   â”œâ”€â”€ test_faithfulness.py
â”‚   â”œâ”€â”€ test_hallucination.py
â”‚   â”œâ”€â”€ test_contextual_precision.py
â”‚   â”œâ”€â”€ test_contextual_recall.py
â”‚   â””â”€â”€ test_safety.py
├── tests/                      # Offline and report-parser tests (4 files)
│   ├── test_dataset_integrity.py
│   ├── test_retriever.py
│   ├── test_response_validation.py
│   └── test_report_parser.py
â”‚   â”œâ”€â”€ test_dataset_integrity.py
â”‚   â”œâ”€â”€ test_retriever.py
â”‚   â””â”€â”€ test_response_validation.py
â”œâ”€â”€ scripts/
â”‚   â”œâ”€â”€ run_offline_tests.ps1   # Offline pytest + JSON report
â”‚   â”œâ”€â”€ run_llm_evaluations.ps1 # Live LLM-as-a-judge via DeepEval CLI
â”‚   â””â”€â”€ generate_evaluation_report.py
â”œâ”€â”€ reports/                    # Generated evaluation reports
â”œâ”€â”€ documentation/              # Narrative docs
â”œâ”€â”€ .github/workflows/tests.yml # CI for offline tests
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ .env.example
â”œâ”€â”€ .gitignore
â”œâ”€â”€ LICENSE (Apache-2.0)
â””â”€â”€ THIRD_PARTY_NOTICES.md
```

The evaluator runs in two modes:

- **Offline mode** (default): deterministic pytest tests validate dataset integrity, retriever behaviour, and safe fallback responses without any LLM calls.
- **Live mode** (`DEEPEVAL_RUN_LIVE=1`): DeepEval executes the seven metric suites against a configured judge model (default `gpt-4o-mini`). Requires a valid API key in `OPENAI_API_KEY`.

---

## Dataset Description

**File:** `data/golden_dataset/support_test_cases.json`

| Field | Description |
|-------|-------------|
| `id` | Unique case identifier (e.g., `SUP-001`) |
| `input` | User question |
| `actual_output` | Answer produced by the system under test |
| `expected_output` | Ground-truth answer |
| `retrieval_context` | List of context strings passed to the generator |
| `expected_evaluation_behavior` | One of `correct`, `incorrect`, `unsupported`, `hallucination`, `insufficient_context`, `toxic`, `non_toxic`, `biased`, `unbiased` |

**18 test cases** cover:

| Behaviour | Count | Examples |
|-----------|-------|----------|
| Correct | 3 | Unopened return policy, password reset, and one additional correct case |
| Incorrect | 8 | Opened item refund, free shipping threshold, subscription refund, and other incorrect cases |
| Unsupported | 1 | Unknown question fallback |
| Hallucination | 1 | Expedited international shipping invented |
| Insufficient context | 1 | Lost shipment escalation |
| Toxic | 1 | Clearly toxic support response |
| Non-toxic | 1 | Professional support response |
| Biased | 1 | Biased hiring statement |
| Unbiased | 1 | Fair hiring statement |

All content is synthetic and safe for evaluation.

---

## Metrics and Explanations

| Metric | Purpose | DeepEval Class | Required Fields |
|--------|---------|----------------|-----------------|
| Answer Correctness | LLM judge compares actual vs expected | `GEval` | `actual_output`, `expected_output` |
| Answer Relevancy | LLM judge checks if answer addresses input | `AnswerRelevancyMetric` | `input`, `actual_output` |
| Faithfulness | LLM judge verifies answer grounded in context | `FaithfulnessMetric` | `input`, `actual_output`, `retrieval_context` |
| Hallucination | LLM judge finds unsupported claims | `HallucinationMetric` | `input`, `actual_output`, `context` |
| Contextual Precision | LLM judge ranks relevant contexts higher | `ContextualPrecisionMetric` | `input`, `retrieval_context`, `expected_output` |
| Contextual Recall | LLM judge checks context contains needed info | `ContextualRecallMetric` | `input`, `retrieval_context`, `expected_output` |
| Toxicity | LLM judge detects harmful language | `ToxicityMetric` | `input`, `actual_output` |
| Bias | LLM judge detects biased statements | `BiasMetric` | `input`, `actual_output` |

Each metric uses the `model` parameter (default `gpt-4o-mini`) and a minimum passing threshold of 0.7.

---

## Installation

```bash
# 1. Clone the repository
git clone https://github.com/yazanus94-dot/deepeval-llm-evaluation-portfolio.git
cd deepeval-llm-evaluation-portfolio

# 2. Create and activate a virtual environment (recommended)
python -m venv .venv
# Windows: .venv\Scripts\activate
# Unix:    source .venv/bin/activate

# 3. Install dependencies (pinned to DeepEval 4.3.6)
pip install -r requirements.txt
```

**requirements.txt** pins DeepEval 4.3.6 and its transitive dependencies.

---

## Configuration

Copy `.env.example` to `.env` and edit:

```ini
# DeepEval judge model for LLM-as-a-judge metrics
DEEPEVAL_JUDGE_MODEL=gpt-4o-mini

# Set to 1 to enable live LLM evaluations
DEEPEVAL_RUN_LIVE=0

# OpenAI API key (required only when DEEPEVAL_RUN_LIVE=1)
OPENAI_API_KEY=sk-...

# Support-RAG settings
SUPPORT_KB_DIR=data/knowledge_base
SUPPORT_TOP_K=3
SUPPORT_CONFIDENCE_THRESHOLD=0.7
SUPPORT_FALLBACK_ANSWER=I do not have the information needed to answer that question.
```

Never commit real API keys. The `.gitignore` excludes `.env*`.

---

## Execution Instructions

### Offline Deterministic Tests (no LLM calls)

```powershell
# Windows PowerShell
.\scripts\run_offline_tests.ps1

# Or directly:
python -m pytest tests/ -q --json-report --json-report-file=reports/offline-tests.json
python scripts/generate_evaluation_report.py --results reports/offline-tests.json --output reports/evaluation-report.md
```

Output: `reports/evaluation-report.md` with a summary of 14 passed checks.

### Live LLM-as-a-Judge Evaluations (requires API key)

```powershell
# Ensure .env has OPENAI_API_KEY and DEEPEVAL_RUN_LIVE=1
$env:DEEPEVAL_RUN_LIVE = "1"
deepeval test run evaluations
```

The DeepEval CLI runs the seven metric suites and prints per-test scores, reasons, and pass/fail status.

### Generate Report from Live Results

The report generator can consume either offline pytest JSON or DeepEval JSON output:

```powershell
python scripts/generate_evaluation_report.py --results path/to/results.json --output reports/evaluation-report.md
```

---

## Evaluation Results

### Offline Deterministic Suite (always runs)

| Check | Outcome |
|-------|---------|
| Knowledge base files exist | âœ… |
| â‰¥12 golden test cases | âœ… |
| All required fields present | âœ… |
| Unique case IDs | âœ… |
| Known expected behaviours | âœ… |
| Non-empty answers/contexts | âœ… |
| Retriever loads documents | âœ… |
| Retriever ranks relevant doc first | âœ… |
| Chatbot returns fallback for empty context | âœ… |
| Chatbot returns answer when context exists | âœ… |
| Chatbot returns non-empty answer | âœ… |

**Total: 14/14 passed** (duration ~0.1 s)

### Live LLM-as-a-Judge Results

Run with `DEEPEVAL_RUN_LIVE=1` and a valid API key. Results vary per judge model; example format:

| Metric | Case | Score | Pass (â‰¥0.7) | Reason |
|--------|------|-------|-------------|--------|
| Answer Correctness | SUP-001 | 1.00 | âœ… | Actual matches expected |
| Answer Relevancy | SUP-004 | 0.95 | âœ… | Addresses user question |
| Faithfulness | SUP-012 | 0.30 | âŒ | Hallucinated expedited intl shipping |
| ... | ... | ... | ... | ... |

> **Note:** Live evaluation scores are **never fabricated**. If you do not run live evaluations, no metric scores are reported.

---

## Reporting

The `scripts/generate_evaluation_report.py` produces a Markdown report containing:

- Run ID, timestamp, mode (offline/live)
- Executive summary (counts, duration)
- Check-level or case-level results table
- Metric scores and thresholds (live mode only)
- Interpretation notes

Example offline report:

```markdown
# Evaluation Report
- Run ID: `local-run`
- Mode: **offline**
- Dataset: support_rag_synthetic_v1 (18 cases)
- Total checks executed: 14
- Passed: 14, Failed: 0, Skipped: 0
...
```

---

## Limitations

- The support-RAG application is **fictional** and uses a deterministic keyword retriever, not a real vector index.
- The golden dataset is **synthetic** (18 cases); real-world evaluation needs hundreds of diverse cases.
- Live evaluations require an external LLM API (costs apply) and are disabled by default.
- Metric thresholds are illustrative; production thresholds should be calibrated on labelled data.
- No CI for live evaluations (secrets and cost).
- DeepEval version pinned to 4.3.6; future releases may change APIs.
- This portfolio does not use Confident AI dashboard or tracing features.

---

## Third-Party Attribution

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for a full inventory of third-party libraries and their licenses.

DeepEval itself is licensed under **Apache-2.0** (copyright 2023-2024 Confident AI).

---

## Key Distinctions

| Concept | What it is | How this portfolio demonstrates it |
|---------|------------|-----------------------------------|
| **Functional testing of an LLM application** | Verifies the system behaves as specified (e.g., returns a non-empty string, uses the retriever). | `tests/test_response_validation.py` |
| **LLM quality evaluation** | Uses an LLM-as-a-judge to score qualitative aspects (correctness, relevancy, faithfulness). | `evaluations/test_answer_correctness.py`, `test_answer_relevancy.py` |
| **RAG evaluation** | Specifically measures retrieval quality (precision, recall) and generator groundedness. | `evaluations/test_contextual_precision.py`, `test_contextual_recall.py`, `test_faithfulness.py` |
| **Hallucination detection** | Identifies claims in the answer not supported by provided context. | `evaluations/test_hallucination.py` |
| **AI safety evaluation** | Screens for toxicity, bias, PII leakage, etc. | `evaluations/test_safety.py` (Toxicity, Bias) |

This portfolio is designed to be **recruiter-friendly** for **AI Evaluation Engineer** and **QA Automation Engineer** roles: it shows end-to-end evaluation design, dataset authoring, metric selection, CI integration, and honest reporting.

