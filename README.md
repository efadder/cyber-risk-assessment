# Cyber Risk Assessment

Score inherent and residual risk, document uncertainty and track treatment decisions with a reproducible risk register.

**Decision** · Which risks need escalation before the next review board? This example uses a 5×5 ordinal matrix and a dated CSV register.

```bash
python risk.py register.csv --as-of 2026-06-30
python -m unittest -v
```

Python 3.10+. The sample ranks **R-02** first with residual score 16 and flags it for escalation. **R-01** is overdue even after its score dropped. All dates, roles and scenarios are illustrative.

## Calibrate before scoring

Agree on a one-year horizon and one business service per scenario. Describe cause → event → consequence. Use the highest credible impact across customer harm, outage, data and contractual obligations. Local leadership must approve the thresholds and exceptions.

| Level | Likelihood anchor | Impact anchor |
|---|---|---|
| 1 | Requires several exceptional conditions | Team absorbs the work |
| 2 | Credible under unusual conditions | Limited internal disruption |
| 3 | Plausible under normal operations | Customer-facing disruption with a workaround |
| 4 | Recurring indicators or recent near miss | Material disruption or sensitive data exposure |
| 5 | Repeated observed events | Sustained loss of a critical service |

Multiply likelihood by impact before controls and again using **verified** safeguards. Do not credit planned work. Scores rank attention and cannot estimate financial loss. Document assumptions and disagreements. Low confidence prompts additional evidence even when a score is low.

| Residual score | Band | Example response |
|---|---|---|
| 1–4 | Low | Owner monitors |
| 5–9 | Moderate | Record a decision and review date |
| 10–15 | High | Assign mitigation and verify progress |
| 16–25 | Critical | Escalate to leadership |

## Worked decision

A quarterly restore test recovered the catalog within the target window. R-01 keeps likelihood 3 because the outage can still occur. Tested recovery lowers impact from 5 to 3. The next test is overdue, so the owner must renew the evidence or revise the impact. A lower score alone cannot close the item.

Use [decision.md](decision.md) for each exception. Reassess on material change or at the recorded date. The program validates completeness and scale, never grants risk acceptance.

---
[João Melo](https://github.com/efadder) · [Security portfolio](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
