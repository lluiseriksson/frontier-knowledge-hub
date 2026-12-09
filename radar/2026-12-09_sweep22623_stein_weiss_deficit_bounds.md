# Sweep #22623 — A characterization of k-linear Stein--Weiss inequalities (`arXiv:2612.10849`, Cycle #2391)

- **Date:** 2026-12-09
- **Paper:** *A characterization of k-linear Stein--Weiss inequalities*, `arXiv:2612.10849` (`k-Linear Stein-Weiss Inequalities & Deficit Characterization (math.CA)`)
- **Contribution:** [#20517 — `contributions/2026-12-09_stein_weiss_deficit_bounds/NOTE.md`](../contributions/2026-12-09_stein_weiss_deficit_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22213` | **Verifier SHA-256:** `4116333e5424d7b29d4a2f359f33551e6a5ac7defdeb1369b1364f8757a29586`
- **Verification:** **CLEAN PASS** — `python -W error verify_stein_weiss_deficit_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SteinWeissDeficitBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q bilinear/k-linear Stein-Weiss scaling, subset deficit hierarchy, and endpoint compatibility checks
- Formalized 20 Init-only Lean 4.36.0 theorems including deficitA_eq_sub_b, deficitA_le_deficitB, and compat_off_pos (ALL_ZERO_BAD)
