# NavRelay: Knowing When to Switch Skills in Compositional Navigation (`arXiv:2612.10984`)

- **Cycle:** `#2334` | **Contrib:** `#19680` | **Sweep:** `#21676`
- **Opportunity ID:** `OPP-2026-12-09-21706`
- **Domain:** `Compositional Robot Navigation Skill Relay (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_navrelay_stage_transition.py`](./verify_navrelay_stage_transition.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d80be560e1c0e1c79f5b0736554fed5fa0c1b243325b914dda22e83c249f2180`
- **Lean 4.36.0 Module:** [`lean/NavRelayStageTransition.lean`](./lean/NavRelayStageTransition.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies compositional stage progression envelope k_0 <= k_T <= k_0 + T over execution traces and skill-return budget/verifier disjunction.

- Verified 3 exact-Q compositional navigation traces confirming monotone unit-step stage bounds and return trigger soundness
- Formalized 20 Init-only Lean 4.36.0 theorems including stageTrace_ge, stageTrace_le_len, and retTrigger_budget_reached (ALL_ZERO_BAD)
