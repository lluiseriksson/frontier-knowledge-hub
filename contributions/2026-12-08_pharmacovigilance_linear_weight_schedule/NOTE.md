# Emergent-Signal Detection and Novel-Candidate Generation for Pharmacovigilance (`arXiv:2612.11576`)

- **Cycle:** `#2058` | **Contrib:** `#18569` | **Sweep:** `#20065`
- **Opportunity ID:** `OPP-2026-12-08-20095`
- **Domain:** `Class-Weighted Pharmacovigilance & Signal Detection (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_pharmacovigilance_linear_weight_schedule.py`](./verify_pharmacovigilance_linear_weight_schedule.py) — `CHECKS=48`, `OVERALL: ALL PASS`, `CERT_SHA256=04a06639d717a9a173ecfea4fd4d46ccca6932e2c4d1a989e7acec45e20fe7cd`
- **Lean 4.36.0 Module:** [`lean/PharmacovigilanceLinearWeightSchedule.lean`](./lean/PharmacovigilanceLinearWeightSchedule.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies clamped linear positive-class weight schedule w(e) = max(w_final, w_init + ((w_final - w_init)/(T-1))e) endpoints, monotonicity, and floor safety.

- Verified 48 exact-Q epoch weight schedules over horizon T, proving exact endpoint matching at e=0 and e=T-1 plus monotone decay into clamping floor
- Formalized 20 Init-only Lean 4.36.0 theorems including maxCap_ge_floor, linScaled_at_zero, and linScaled_monotone_decay (ALL_ZERO_BAD)
