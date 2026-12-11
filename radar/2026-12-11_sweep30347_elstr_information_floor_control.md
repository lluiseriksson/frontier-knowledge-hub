# Sweep #30347 — The Learning Self-Tuning Regulator Revived and Extended for Robot Tasks That Repeat but Not Exactly (`arXiv:2612.15397`, Cycle #3441)

- **Date:** 2026-12-11
- **Paper:** *The Learning Self-Tuning Regulator Revived and Extended for Robot Tasks That Repeat but Not Exactly*, `arXiv:2612.15397` (`Systems and Control (eess.SY); Robotics (cs.RO)`)
- **Contribution:** [#27196 — `contributions/2026-12-11_elstr_information_floor_control/NOTE.md`](../contributions/2026-12-11_elstr_information_floor_control/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30252` | **Verifier SHA-256:** `f379ee7681e0981ce8032e785d2012bd1c73af88d5694ef57b31b025e1559cc3`
- **Verification:** **CLEAN PASS** — `python -W error verify_elstr_information_floor_control.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ElstrInformationFloorControl.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q LSTR/ELSTR control suites confirming stationary information lower bound 6/5 vs LSTR exponential collapse, 48-condition stats, and CI convex precision bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including elstr_info_floor_preserved, ci_precision_lower_bound, and lstr_decay_monotone (ALL_ZERO_BAD)
