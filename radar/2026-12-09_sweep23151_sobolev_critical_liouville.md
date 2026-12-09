# Sweep #23151 — Sharp Liouville Dichotomy and Rigidity at the Sobolev Critical Threshold (`arXiv:2612.10688`, Cycle #2475)

- **Date:** 2026-12-09
- **Paper:** *Sharp Liouville Dichotomy and Rigidity at the Sobolev Critical Threshold*, `arXiv:2612.10688` (`Semilinear Elliptic PDEs & Sobolev Critical Threshold Rigidity (math.AP)`)
- **Contribution:** [#20980 — `contributions/2026-12-09_sobolev_critical_liouville/NOTE.md`](../contributions/2026-12-09_sobolev_critical_liouville/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22677` | **Verifier SHA-256:** `de6ac0c161a2bd4c64ea74b96b3b322525ac54f7dd164636cfbc0e96fbcde906`
- **Verification:** **CLEAN PASS** — `python -W error verify_sobolev_critical_liouville.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SobolevCriticalLiouville.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Sobolev critical exponent, Aubin-Talenti bubble Laplacian, and Serrin constant c_N > 0 checks for N >= 3
- Formalized 20 Init-only Lean 4.36.0 theorems including sob_two_star_sub_den, sob_two_star_gt_two, and serrin_const_nonneg (ALL_ZERO_BAD)
