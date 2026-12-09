# A Scalable Configuration-Search Framework for Multi-Agent Path Finding with Precedence Constraints (`arXiv:2612.10390`)

- **Cycle:** `#2593` | **Contrib:** `#21483` | **Sweep:** `#23714`
- **Opportunity ID:** `OPP-2026-12-09-23619`
- **Domain:** `Multi-Agent Path Finding, Precedence DAGs & Configuration Search (cs.MA, cs.RO)`
- **Python Verifier (`-W error`):** [`verify_mapf_precedence_dag_config.py`](./verify_mapf_precedence_dag_config.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=123c6b7578cd65fd403ce26f6d4f1d6d450f34944008ddf905f85d1230f45872`
- **Lean 4.36.0 Module:** [`lean/MapfPrecedenceDagConfig.lean`](./lean/MapfPrecedenceDagConfig.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies strict acyclic event timing tau_Pi(u) < tau_Pi(v), monotone progress k_i <= k_i' <= m_i, and wait-free zero terminal cost.

- Verified 3 exact acyclic precedence depth, monotone event-progress vector, and terminal dwell zero-cost checks
- Formalized 20 Init-only Lean 4.36.0 theorems including advance_reduces_remaining, remaining_events_nonneg, and precedence_strict_step (ALL_ZERO_BAD)
