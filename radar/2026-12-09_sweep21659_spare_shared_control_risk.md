# Sweep #21659 — SPARE: Learning Safety-Aware Shared Control of Quadrotors (`arXiv:2612.11025`, Cycle #2317)

- **Date:** 2026-12-09
- **Paper:** *SPARE: Learning Safety-Aware Shared Control of Quadrotors*, `arXiv:2612.11025` (`Safety-Aware Quadrotor Shared Control (cs.RO)`)
- **Contribution:** [#19663 — `contributions/2026-12-09_spare_shared_control_risk/NOTE.md`](../contributions/2026-12-09_spare_shared_control_risk/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21689` | **Verifier SHA-256:** `c0e980db010de0676f71dfb305e7d81a890589f91bcaa665c354ed6c5bcbcb49`
- **Verification:** **CLEAN PASS** — `python -W error verify_spare_shared_control_risk.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SpareSharedControlRisk.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quadrotor shared-control trajectories confirming clipped mixing bounds and zero relative penalty whenever agent risk <= pilot risk
- Formalized 20 Init-only Lean 4.36.0 theorems including reluPos_add_flip_eq_absVal, fullRisk_mono, and relPen_zero_when_safer (ALL_ZERO_BAD)
