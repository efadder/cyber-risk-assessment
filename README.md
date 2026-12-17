# Continuous Cyber Risk Intelligence

**Can the person who implemented a fix close their own risk?**

![Sample outcomes](preview.svg)

Replay an ordered register of actions across three fictional services. Reconstruct ownership and supporting evidence, flag overdue work and separate implementation from independent verification. Feed another snapshot into the same command after each review cycle.

## Decision experiment

**What happens when an independent reviewer returns a fix?** A failed retest belongs to the first submission. The second submission keeps the earlier event in the history and starts with no review of its own. An independent verifier must retest it.

| Last action | State | Submitted evidence | Review evidence |
|---|---|---|---|
| reject | Assigned | Record-2 | Retest failed |
| submit | Verification | New fix | Pending |
| verify | Closed | New fix | Retest passed |

Run [experiment.py](experiment.py) to reproduce the table using only the included sample. The [contract tests](test_contract.py) compare its output with this page.

## Try it offline

Download or clone this repository. From the repository root, run the following with Python 3.11+ using only the standard library. The sample is fictional. No credentials or cloud account are needed.

```sh
python run.py --check
python experiment.py
python -m unittest discover -v
python run.py
```

Open `local/index.html` in a browser. Filter by outcome, search the evidence and expand a decision to see its owner and next action.

[Example input](examples/input.json) · [Machine-readable output](examples/result.json) · [Decision logic](engine.py) · [Edge cases](test_engine.py)

## What the sample shows

| Subject | Decision | Evidence |
|---|---|---|
| R1 · Catalog | CLEAR | Closed |
| R2 · Reporting | HOLD | Accepted |
| R3 · Identity | REVIEW | Verification |

**Change one assumption.** Move as_of one day earlier. The accepted exception changes from hold to review. Try changing the verifier to the risk owner and observe a rejected transition.

## Review boundaries

Actor, owner and reviewer identifiers in this example are case-insensitive and trimmed. Supply stable identifiers from the same namespace.

This educational workflow trusts authenticated upstream events. The input file itself is mutable. Use immutable event storage and authorization in a real service. An acceptance expires at the start of its expiry date. Review due dates are inclusive escalation boundaries. No timers, messages or ticket updates are triggered.

Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input, a reference mismatch or an I/O error returns 2. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

`python run.py --check` compares the input digest, ordered decisions, owners, evidence, actions and metrics with [the saved report](examples/result.json) and checks [expected statuses](examples/expected.json). It writes no report. A match means the example was reproduced, including any holds. The loader rejects duplicate JSON keys and non-finite numbers.

Use `python run.py --benchmark` to time 51 local evaluations. The timing excludes file access and rendering.

[Risk scoring exercise](FOUNDATIONS.md) · [Decision record](decision.md)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
