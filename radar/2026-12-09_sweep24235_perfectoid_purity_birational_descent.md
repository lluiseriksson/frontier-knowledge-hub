# Sweep #24235 — Birational descent of perfectoid purity (`arXiv:2612.10164`, Cycle #2669)

- **Date:** 2026-12-09
- **Paper:** *Birational descent of perfectoid purity*, `arXiv:2612.10164` (`Algebraic Geometry, Perfectoid Purity & Formal Descent (math.AG)`)
- **Contribution:** [#21904 — `contributions/2026-12-09_perfectoid_purity_birational_descent/NOTE.md`](../contributions/2026-12-09_perfectoid_purity_birational_descent/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24140` | **Verifier SHA-256:** `0342b5ef73354e14fe649d2d587e1729888c70017d32ad9d4fce3ac4e58b5d17`
- **Verification:** **CLEAN PASS** — `python -W error verify_perfectoid_purity_birational_descent.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PerfectoidPurityBirationalDescent.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q graded section ring Hilbert sums, local-global S^0_pfd comparison, and ind-split rank monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ind_split_defect_additive, cohomological_vanishing_above_dim, and descent_square_commutativity (ALL_ZERO_BAD)
