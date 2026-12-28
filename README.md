# chronology-citation-checks

Synthetic assertion and citation checks for personal-injury chronologies.

**Disclosure:** all 18 mini-cases, people, providers, dates, and amounts are invented. No PHI, no real records, no company branding, no legal advice, no demand-letter generation, and no claim that any real product has these bugs. This proves checker design and failure taxonomy on a disclosed synthetic set, not production extraction accuracy.

## Why

A citation can resolve and still not support the claim. This tiny deterministic checker validates candidate chronology/demand claims against an invented evidence ledger:

- assertion status: supported / qualified / unsupported / unknown / abstain
- negation, rule-out, and family history credited as present
- amended/superseded date, duplicate bill, billed vs paid vs lien
- treatment gap vs missing record
- chronology merge/split, laterality, provider identity
- citation span support, causation and future-care overclaim
- cross-case leakage, selective omission of normal imaging

No LLM judge is the checker of record.

## Run

```bash
python3 checker.py
python3 checker.py --json
python3 tests/test_checker.py
```

## Results on synthetic set

- 18 cases, 54 candidate claims
- Checker correct: 54/54
- Fluent-but-wrong claims caught: 18/18
- Unsupported auto-accepted after checker: 0
- Abstention correct: 24/24
- Citation-support cases caught: 3/3
- Billing cases caught: 2/2
- Chronology/date cases caught: 3/3
- Regression diff vs naive “citation resolves” baseline: fixed 18, newly broken 0

See `report.md` for worked examples and limits. A paid sprint version would run the same gate on synthetic or redacted cases under agreed security/data terms, measuring reviewer correction burden and cost per accepted case.
