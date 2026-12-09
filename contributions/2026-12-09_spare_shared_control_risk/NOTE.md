# SPARE: Learning Safety-Aware Shared Control of Quadrotors (`arXiv:2612.11025`)

- **Cycle:** `#2317` | **Contrib:** `#19663` | **Sweep:** `#21659`
- **Opportunity ID:** `OPP-2026-12-09-21689`
- **Domain:** `Safety-Aware Quadrotor Shared Control (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_spare_shared_control_risk.py`](./verify_spare_shared_control_risk.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c0e980db010de0676f71dfb305e7d81a890589f91bcaa665c354ed6c5bcbcb49`
- **Lean 4.36.0 Module:** [`lean/SpareSharedControlRisk.lean`](./lean/SpareSharedControlRisk.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SPARE paired relative risk hinge [rho_a - rho_u]_+ identities and full safety envelope max(rho_a, max(rho_prox, rho_vel)) monotonicity.

- Verified 3 exact-Q quadrotor shared-control trajectories confirming clipped mixing bounds and zero relative penalty whenever agent risk <= pilot risk
- Formalized 20 Init-only Lean 4.36.0 theorems including reluPos_add_flip_eq_absVal, fullRisk_mono, and relPen_zero_when_safer (ALL_ZERO_BAD)
