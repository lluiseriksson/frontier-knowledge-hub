# Sweep #23714 — A Scalable Configuration-Search Framework for Multi-Agent Path Finding with Precedence Constraints (`arXiv:2612.10390`, Cycle #2593)

- **Date:** 2026-12-09
- **Paper:** *A Scalable Configuration-Search Framework for Multi-Agent Path Finding with Precedence Constraints*, `arXiv:2612.10390` (`Multi-Agent Path Finding, Precedence DAGs & Configuration Search (cs.MA, cs.RO)`)
- **Contribution:** [#21483 — `contributions/2026-12-09_mapf_precedence_dag_config/NOTE.md`](../contributions/2026-12-09_mapf_precedence_dag_config/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23619` | **Verifier SHA-256:** `123c6b7578cd65fd403ce26f6d4f1d6d450f34944008ddf905f85d1230f45872`
- **Verification:** **CLEAN PASS** — `python -W error verify_mapf_precedence_dag_config.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MapfPrecedenceDagConfig.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact acyclic precedence depth, monotone event-progress vector, and terminal dwell zero-cost checks
- Formalized 20 Init-only Lean 4.36.0 theorems including advance_reduces_remaining, remaining_events_nonneg, and precedence_strict_step (ALL_ZERO_BAD)
