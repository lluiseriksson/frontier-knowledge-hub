# Minimax Optimality of the Moderated MMD and Empirical Moderated MMD Based Two-Sample Test (`arXiv:2612.09468`)

- **Cycle:** `#2941` | **Contrib:** `#24086` | **Sweep:** `#26732`
- **Opportunity ID:** `OPP-2026-12-10-26637`
- **Domain:** `Statistical Theory & Machine Learning (math.ST; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_moderated_mmd.py`](./verify_moderated_mmd.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7607aa84941261ef1daf9d3d3829f4c9b8b756ded2c80cfe204b6de0261bdf8d`
- **Lean 4.36.0 Module:** [`ModeratedMMDTwoSample.lean`](./ModeratedMMDTwoSample.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Sherman-Morrison exact RKHS resolvent kernel identity lem:exact_exp_KA over exact Q Gram matrices, unbiased U-statistic MMD^2 eq:M3D, and permutation type-I error control lem:rej_rule_equi / thm:type_one_error.

- Verified 3 exact-Q suites covering moderated RKHS Woodbury inversion, empirical U-statistic shift invariance, and S_4 permutation level bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including u_stat_denom_pos, self_pair_diag_cancel, and linear_mmd_nonneg_witness (ALL_ZERO_BAD)
