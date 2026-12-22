# AI in Pharma — Readiness & Vendor Evaluation Lab

By Aventure Cloud

## Recruiter summary

Executable establish-before-expanding discipline: seven readiness items with an expansion gate that cannot be bypassed, a decision-support map separating AI-supported work from human decisions, field-level vendor accuracy with escaped errors counted separately, preparation-plus-review time as one budget, and hours-of-work versus weeks-of-waiting. Offline, deterministic, standard library only, fictional data. 19 tests.

## Architecture

```mermaid
flowchart LR
  Question[Defined question + owner] --> Evidence[Usable evidence + review]
  Evidence --> Performance[Field-level performance evidence]
  Performance --> Gate[Expansion gate: no bypass]
  Gate --> Expand[Expand only what testing supports]
```

## How it works

Core logic lives in `src/` as small dataclasses and pure functions. `demo.py` prints a worked fictional example; `eval_gate.py` checks real behaviour including reject and bypass cases and exits non-zero on failure. Knowledge notes are in `knowledge/`. Part 9 of the AI in Pharma 2027 set: establish before expanding in 2027.

## Real run output

`python3 demo.py`:

```text
Readiness score: 0.857
Not established: ['performance_evidence']
Expansion refused: expansion blocked, not established: performance_evidence
{'decision': 'assemble_batch_history', 'mode': 'support', 'evidence_needed': 'verified batch/lot links, missing items flagged'}
{'decision': 'determine_root_cause', 'mode': 'human_decides', 'evidence_needed': 'investigator judgment; AI assembles evidence only'}
{'decision': 'release_batch', 'mode': 'human_decides', 'evidence_needed': 'authorized quality decision; never delegated to a model'}
Vendor evaluation: {'field_accuracy': {'batch_id': 0.99, 'lot_id': 0.95, 'hold_time': 0.88, 'signature_date': 0.98}, 'overall_accuracy': 0.95, 'escaped_error_rate': 0.0238, 'worst_field': 'hold_time', 'total_hours_after': 4.0, 'net_hours_saved': 2.0}
Budget: {'work_hours': 16.5, 'review_hours': 3.0, 'total_human_hours': 19.5, 'calendar_weeks_waiting': 3.57, 'note': 'cutting drafting hours does not cut waiting unless the queue changes'}
```

`python3 eval_gate.py`:

```text
PASS: fully established use can expand
PASS: force_expand bypass rejected
PASS: root cause stays human decision
PASS: inconsistent field counts rejected
PASS: worst field exposed despite good aggregate
PASS: review time counted in savings
GATE: PASS
```

## How to run

```bash
python3 demo.py
python3 eval_gate.py
uv run --with pytest pytest -q
```

## Honest limits

Fictional offline data only; nothing here connects to a real plant, quality system or model, and nothing here is regulatory or legal advice. The gates model evidence discipline; a real site applies its own approved procedures.
