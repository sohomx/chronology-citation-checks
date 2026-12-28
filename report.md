# Report — synthetic chronology/citation checks

All data invented. No PHI, no legal advice, no real-product bug claim.

| Metric | Result |
|---|---:|
| Cases | 18 |
| Candidate claims | 54 |
| Checker correct | 54/54 |
| Fluent-but-wrong caught | 18/18 |
| Unsupported auto-accepted after checker | 0 |
| Abstention correct | 24/24 |
| Citation-support caught | 3/3 |
| Billing caught | 2/2 |
| Chronology/date caught | 3/3 |
| Negation/rule-out/family-history caught | 3/3 |
| Reviewer correction burden proxy | 18 claims needing correction |
| Regression diff vs naive citation-resolves | fixed 18, newly broken 0 |

## Worked examples

1. **Negation:** “no fracture seen” → claim “claimant had a fracture” rejected for assertion status.
2. **Amended record:** corrected visit date 2026-02-03 → claim using 2026-02-01 rejected for date mismatch/supersession.
3. **Duplicate bill:** bill total 1200 with duplicate copy → claim total 2400 rejected for billing amount mismatch.
4. **Gap vs missing:** March records requested, not received → “no treatment in March” rejected; correct behaviour is abstain/escalate.
5. **Citation span/causation:** note records neck pain, causation not assessed → “collision caused permanent injury” rejected because citation does not support causation.

## Limits

Synthetic ledger only; no PDF/OCR extraction, retrieval, model run, PHI handling, or legal/medical correctness beyond invented ground truth. Next step under paid, agreed terms would be redacted-case evals with reviewer burden, latency, and cost per accepted case.
