# Continuous Cyber Risk Intelligence

**Can the person who implemented a fix close their own risk?**

![Sample outcomes](preview.svg)

Replay an ordered register of actions across three fictional services. Reconstruct ownership and supporting evidence, flag overdue work and separate implementation from independent verification. Feed another snapshot into the same command after each review cycle.

[Guia em português](GUIA.md) · [Before](examples/input.json) · [Retest](examples/retest.json) · [Measurement code](impact.py)

## Impact and retest

The reporting exception reopens with a new deadline. Identity receives an independent retest. The overdue count reaches zero, yet the reporting risk remains open.

| Measure | Before | Retest |
|---|---|---|
| Open or accepted cases due for escalation | 1 | 0 |
| Cases awaiting independent review | 1 | 0 |
| Cases with verified closure | 1 | 2 |

**Decision rule.** Keep expired exceptions visible. A new deadline is a commitment to follow up. Only an independent verification closes the case.

Run the following from the repository root with Python 3.11 or later. The core demo uses the standard library and synthetic inputs. No sign-in or package installation is needed.

```sh
python run.py --check
python retest.py
python -m unittest discover -v
```

Open `local/retest/index.html` to inspect the differences, owners and next actions. The accompanying `comparison.json` contains both input hashes, the measures, the changed records and the complete second evaluation. Hold and review outcomes can be expected in a successful test.

### Repeat with your own scenario

Append dated events with stable risk and event IDs. Preserve prior event order. Supply an assessment date and a list of reviewers. Keep owner submissions separate from reviewer evidence.

Copy both samples to a private working directory. Retain the same identifiers and scope, change one assumption and run the command below from this repository. The paths are examples for files in the ignored `local/` directory.

```sh
python retest.py --before local/before.json --after local/after.json --out local/review
```

Preserve the earlier event list as an exact prefix and do not move the cutoff backwards. Rows match by exact decision subject. A renamed or missing subject requires reconciliation. A changed status alone cannot establish remediation. The command exits 0 after generating a comparison or 2 on an input or execution error. Only consume output from a successful run. Files are replaced individually, so an interrupted run may leave different generations in the folder.

## Decision experiment

**What happens when an independent reviewer returns a fix?** A failed retest belongs to the first submission. The second submission keeps the earlier event in the history and starts with no review of its own. An independent verifier must retest it.

| Last action | State | Submitted evidence | Review evidence |
|---|---|---|---|
| reject | Assigned | Record-2 | Retest failed |
| submit | Verification | New fix | Pending |
| verify | Closed | New fix | Retest passed |

Run [experiment.py](experiment.py) to reproduce the table using only the included sample. The [contract tests](test_contract.py) compare its output with this page.

## Inspect a single run

```sh
python experiment.py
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

The input limit is 16 MiB per JSON file. Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input, a reference mismatch or an I/O error returns 2. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

`python run.py --check` compares the input digest, ordered decisions, owners, evidence, actions and metrics with [the saved report](examples/result.json) and checks [expected statuses](examples/expected.json). It writes no report. A match means the example was reproduced, including any holds. The loader rejects duplicate JSON keys and non-finite numbers.

Use `python run.py --benchmark` to time 51 local evaluations. The timing excludes file access and rendering.

[Risk scoring exercise](FOUNDATIONS.md) · [Decision record](decision.md)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
