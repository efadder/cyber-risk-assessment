# Continuous Cyber Risk Intelligence

**Can the person who implemented a fix close their own risk?**

![Sample outcomes](preview.svg)

Replay an ordered register of actions across three fictional services. Reconstruct ownership and supporting evidence, flag overdue work and separate implementation from independent verification. Feed another snapshot into the same command after each review cycle.

## Try it offline

Download or clone this repository. From the repository root, run the following with Python 3.11+ using only the standard library. The sample is fictional. No credentials or cloud account are needed.

```sh
python run.py
python -m unittest discover -v
python run.py --benchmark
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

This educational workflow trusts authenticated upstream events. The input file itself is mutable. Use immutable event storage and authorization in a real service. An acceptance expires at the start of its expiry date. Review due dates are inclusive escalation boundaries. No timers, messages or ticket updates are triggered.

Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input exits nonzero. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

The submitted fixture produced 3 decisions. The local run passed 10 Python tests on Python 3.12.16. The benchmark measured median 0.0106 ms | p95 0.0157 ms across 51 warm evaluations of this small fixture on one shared Linux worker. Timing excludes I/O, rendering and setup. This is a reproducibility check, not a throughput or production claim.

[Risk scoring exercise](FOUNDATIONS.md) · [Decision record](decision.md)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
