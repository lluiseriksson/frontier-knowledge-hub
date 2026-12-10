# Sweep #26732 — Minimax Optimality of the Moderated MMD and Empirical Moderated MMD Based Two-Sample Test (`arXiv:2612.09468`, Cycle #2941)

- **Date:** 2026-12-10
- **Paper:** *Minimax Optimality of the Moderated MMD and Empirical Moderated MMD Based Two-Sample Test*, `arXiv:2612.09468` (`Statistical Theory & Machine Learning (math.ST; cs.LG)`)
- **Contribution:** [#24086 — `contributions/2026-12-10_moderated_mmd_two_sample/NOTE.md`](../contributions/2026-12-10_moderated_mmd_two_sample/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26637` | **Verifier SHA-256:** `7607aa84941261ef1daf9d3d3829f4c9b8b756ded2c80cfe204b6de0261bdf8d`
- **Verification:** **CLEAN PASS** — `python -W error verify_moderated_mmd.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ModeratedMMDTwoSample.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering moderated RKHS Woodbury inversion, empirical U-statistic shift invariance, and S_4 permutation level bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including u_stat_denom_pos, self_pair_diag_cancel, and linear_mmd_nonneg_witness (ALL_ZERO_BAD)
