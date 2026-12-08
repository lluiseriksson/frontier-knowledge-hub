# Sweep #20065 — Emergent-Signal Detection and Novel-Candidate Generation for Pharmacovigilance (`arXiv:2612.11576`, Cycle #2058)

- **Date:** 2026-12-08
- **Paper:** *Emergent-Signal Detection and Novel-Candidate Generation for Pharmacovigilance*, `arXiv:2612.11576` (`Class-Weighted Pharmacovigilance & Signal Detection (cs.AI)`)
- **Contribution:** [#18569 — `contributions/2026-12-08_pharmacovigilance_linear_weight_schedule/NOTE.md`](../contributions/2026-12-08_pharmacovigilance_linear_weight_schedule/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20095` | **Verifier SHA-256:** `04a06639d717a9a173ecfea4fd4d46ccca6932e2c4d1a989e7acec45e20fe7cd`
- **Verification:** **CLEAN PASS** — `python -W error verify_pharmacovigilance_linear_weight_schedule.py` -> `CHECKS=48`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PharmacovigilanceLinearWeightSchedule.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 48 exact-Q epoch weight schedules over horizon T, proving exact endpoint matching at e=0 and e=T-1 plus monotone decay into clamping floor
- Formalized 20 Init-only Lean 4.36.0 theorems including maxCap_ge_floor, linScaled_at_zero, and linScaled_monotone_decay (ALL_ZERO_BAD)
