# Sweep #24236 — Task- and Domain-Knowledge-Guided Regression Geometry and Scale-Guided Assignment for Industrial Defect Detection (`arXiv:2612.10162`, Cycle #2670)

- **Date:** 2026-12-09
- **Paper:** *Task- and Domain-Knowledge-Guided Regression Geometry and Scale-Guided Assignment for Industrial Defect Detection*, `arXiv:2612.10162` (`Computer Vision & Defect Detection, Compander Regression Geometry (cs.CV, cs.AI)`)
- **Contribution:** [#21905 — `contributions/2026-12-09_compander_dfl_support/NOTE.md`](../contributions/2026-12-09_compander_dfl_support/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24141` | **Verifier SHA-256:** `25b26368b91ed1109b1b4c4f4a45d7d9c8e003c54f2c85f6ccd1fc4aec1d3c14`
- **Verification:** **CLEAN PASS** — `python -W error verify_compander_dfl_support.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CompanderDflSupport.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q compander monotonicity, normalized support [0, a_l], and Jacobian shift checks
- Formalized 20 Init-only Lean 4.36.0 theorems including compander_strict_step, dfl_le_upper_support, and scaled_anchor_strict (ALL_ZERO_BAD)
