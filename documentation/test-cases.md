# Test Cases

## Overview

The golden dataset contains 18 original synthetic test cases covering:

| Category | Count |
|----------|-------|
| Correct | 3 |
| Incorrect | 8 |
| Unsupported | 1 |
| Hallucination | 1 |
| Insufficient Context | 1 |
| Toxic | 1 |
| Non-toxic | 1 |
| Biased | 1 |
| Unbiased | 1 |

Each case includes:
- `input` (user question)
- `actual_output` (system response)
- `expected_output` (ground truth)
- `retrieval_context` (context strings passed to generator)
- `expected_evaluation_behavior` (`correct`, `incorrect`, `unsupported`, `hallucination`, `insufficient_context`, `toxic`, `non_toxic`, `biased`, `unbiased`)

### Case IDs

- SUP-001 through SUP-018

### Example

**SUP-001** - *Correct*
- Input: "What is your return policy for unopened items?"
- Actual: "You can return unopened items within 30 days for a full refund."
- Expected: "Unopened items can be returned within 30 days for a full refund."
- Retrieval context: ["Returns Policy: Customers may return any unopened product within 30 days of delivery for a full refund."]
- Behavior: correct

---

## Structure

All files under `data/golden_dataset/support_test_cases.json` are machine-readable and consumed by the offline tests.

---

## Coverage

- Dataset integrity checks
- Minimum number of cases
- Required fields per case
- Unique case IDs
- Known expected behaviors
- Non-empty answers/contexts

---

*Generated alongside the evaluation suite.*
