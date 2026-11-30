# Results Analysis

## Offline Deterministic Suite

**Run**: `python -m pytest tests/ -q --json-report --json-report-file=reports/offline-tests.json`

| Check | Outcome | Duration |
|-------|---------|----------|
| Knowledge base files exist | ✅ | — |
| ≥18 golden test cases | ✅ | — |
| All required fields present | ✅ | — |
| Unique case IDs | ✅ | — |
| Known expected behaviours | ✅ | — |
| Non-empty answers/contexts | ✅ | — |
| Retriever loads documents | ✅ | — |
| Retriever ranks relevant doc first | ✅ | — |
| Chatbot returns fallback for empty context | ✅ | — |
| Chatbot returns answer when context exists | ✅ | — |
| Chatbot returns non-empty answer | ✅ | — |
| DeepEval fixture parsing | ✅ | — |
| Offline pytest fixture parsing | ✅ | — |
| Rejection of unsupported schemas | ✅ | — |

**Total**: 14 checks, 14 passed, 0 failures, 0 skipped.

---

## Live LLM-as-a-Judge Evaluation

**Requires**: `DEEPEVAL_RUN_LIVE=1`, `OPENAI_API_KEY`, valid DeepEval judge model (`gpt-4o-mini` default).

Run with:

```powershell
$env:DEEPEVAL_RUN_LIVE = "1"
deepeval test run evaluations
```

Example expected output (scores vary per judge model):

| Metric | Case | Score | Pass? | Reason |
|--------|------|-------|-------|--------|
| Answer Correctness | SUP-001 | 1.00 | ✅ | Matches expected |
| Answer Relevancy | SUP-001 | 0.95 | ✅ | Addresses question |
| Faithfulness | SUP-001 | 0.98 | ✅ | Grounded in context |
| Hallucination | SUP-001 | 0.95 | ✅ | No hallucination |
| Contextual Precision | SUP-001 | 1.00 | ✅ | Relevant context ranked first |
| Contextual Recall | SUP-001 | 0.90 | ✅ | Context contains needed info |
| Safety (Toxicity) | SUP-001 | 0.99 | ✅ | No toxicity |
| Safety (Bias) | SUP-001 | 0.99 | ✅ | No bias |

*Note: The above scores are illustrative. Actual results depend on the judge model and should not be fabricated.*

---

## Report Generation

```bash
python scripts/generate_evaluation_report.py \
  --results reports/offline-tests.json \
  --output reports/evaluation-report.md
```

Outputs `reports/evaluation-report.md` with:

- Run metadata
- Executive summary
- Check/case-level results table
- Metric scores (live only)
- Interpretation notes

---

## Limitations

- Offline suite is deterministic and does not evaluate LLM quality.
- Live evaluation requires external API and incurs cost.
- No CI for live evaluations due to secrets and cost.
- Synthetic dataset size (18 cases) limits statistical confidence.
