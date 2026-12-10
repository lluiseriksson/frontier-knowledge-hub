# Sweep #26235 — The One-Phase Problem: Nondegeneracy and Uniqueness of Two-Ended Solutions (`arXiv:2612.09595`, Cycle #2889)

- **Date:** 2026-12-10
- **Paper:** *The One-Phase Problem: Nondegeneracy and Uniqueness of Two-Ended Solutions*, `arXiv:2612.09595` (`Partial Differential Equations & Free Boundary Problems (math.AP)`)
- **Contribution:** [#23654 — `contributions/2026-12-10_one_phase_jacobi_nondegeneracy/NOTE.md`](../contributions/2026-12-10_one_phase_jacobi_nondegeneracy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26140` | **Verifier SHA-256:** `6ec03130e0a3c97933f2742831ec06efd4321869a7a36d0c712113f2fc937ac`
- **Verification:** **CLEAN PASS** — `python -W error verify_one_phase_jacobi.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OnePhaseJacobiNondegeneracy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q/symbolic suites covering Delta(u) = 0 => Delta(u - X.grad u) = 0 in R^4, homogeneous Euler flips, and unit-slope gradient normalization (1/3, 2/3, 2/3, 0)
- Formalized 20 Init-only Lean 4.36.0 theorems including laplacian_dilation_commutator, euler_homog_deg2_z_flip, and dimension_three_decay_neg (ALL_ZERO_BAD)
