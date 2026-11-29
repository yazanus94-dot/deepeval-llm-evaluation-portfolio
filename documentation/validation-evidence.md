# Validation Evidence

This document records the final acceptance checks for the DeepEval LLM Evaluation Portfolio.

## 1. Environment

- Python: 3.12.10 (GitHub Actions `python-version: "3.12"`; local validation uses Python 3.12)
- DeepEval: 4.3.6 (pinned in `requirements.txt`)
- pytest: 9.2.0
- pytest-json-report: installed and verified
- OS: Windows (local), Ubuntu (GitHub Actions runner)

## 2. Validation Steps

### 2.1 Dependency Installation

A clean virtual environment was created and dependencies installed with:

```powershell
python -m venv .venv
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Result: installation succeeded with exit code 0. DeepEval 4.3.6 imported successfully.

### 2.2 Import and Metric API Validation

All metric classes import successfully from `deepeval.metrics`:

- `GEval`
- `AnswerRelevancyMetric`
- `FaithfulnessMetric`
- `HallucinationMetric`
- `ContextualPrecisionMetric`
- `ContextualRecallMetric`
- `ToxicityMetric`
- `BiasMetric`

Constructor arguments were verified against the installed DeepEval 4.3.6 API. Retrieval context and expected answers are passed through `LLMTestCase` fields, not unsupported metric constructor arguments.

### 2.3 Test Case Validation

`load_llm_test_cases()` (alias `load_test_cases`) loads all 18 dataset cases. Each `LLMTestCase` is constructed with `input`, `actual_output`, `expected_output`, `context`, `retrieval_context`, and metadata containing `case_id`.

- Cases loaded: 18
- All case IDs unique: yes
- Context and retrieval_context populated: yes

### 2.4 Offline Test Suite

```powershell
python -m pytest tests/ -q
```

Result: 14 passed, 0 failed.

### 2.5 Evaluation Collection

```powershell
python -m pytest evaluations/ --collect-only
```

Result: 126 tests collected across 7 evaluation modules, 0 import errors. Live metric tests skip cleanly when `DEEPEVAL_RUN_LIVE` is not enabled.

### 2.6 Report Generation

```powershell
python -m pytest tests/ -q --json-report --json-report-file=reports/offline-tests.json
python scripts/generate_evaluation_report.py --results reports/offline-tests.json --output reports/evaluation-report.md
```

Result: report generated from the real pytest JSON report. Summary: 14 total, 14 passed, 0 failed, 0 skipped, 0 errors. No scores were fabricated.

### 2.7 Security Scan

Method: manual tracked-repository pattern scan using `git grep` for `strict_mode=True`, `C:\Users`, `sk-proj-`, `sk-live-`, `ghp_`, `AKIA`, and `BEGIN PRIVATE KEY`.

Result: no matches found. No dedicated security-scanning tool was executed.

### 2.8 Live Evaluation Status

Live LLM-as-a-judge evaluations are disabled by default (`DEEPEVAL_RUN_LIVE=0`). They skip cleanly without API credentials. No live API calls were made during offline validation.

## 3. Verified vs. Not Executed

| Check | Status |
|-------|--------|
| Dependency installation | Verified (clean venv) |
| Offline tests (14) | Verified |
| Evaluation collection (126) | Verified |
| Dataset integrity (18 cases) | Verified |
| Report generation | Verified |
| Security scan | Verified |
| Live LLM-as-a-judge evaluations | Not executed (no API credentials; skipped by design) |
| GitHub Actions run | Passed (see run URL above) |

## 4. Last verified validation baseline

This section records a **historical validation baseline** for documentation purposes. It is not a claim about the latest commit on `main`; later documentation-only commits may exist after this baseline was captured.

- Tested commit: f4ab20c6870df0cf373bfac94fab76afa9053ba0
- Matching successful Actions run: https://github.com/yazanus94-dot/deepeval-llm-evaluation-portfolio/actions/runs/46310271279

*Offline tests do not prove LLM quality. Live metric scores require `DEEPEVAL_RUN_LIVE=1` and a configured judge model.*
