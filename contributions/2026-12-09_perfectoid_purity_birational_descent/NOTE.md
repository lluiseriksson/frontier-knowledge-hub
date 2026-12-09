# Birational descent of perfectoid purity (`arXiv:2612.10164`)

- **Cycle:** `#2669` | **Contrib:** `#21904` | **Sweep:** `#24235`
- **Opportunity ID:** `OPP-2026-12-09-24140`
- **Domain:** `Algebraic Geometry, Perfectoid Purity & Formal Descent (math.AG)`
- **Python Verifier (`-W error`):** [`verify_perfectoid_purity_birational_descent.py`](./verify_perfectoid_purity_birational_descent.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0342b5ef73354e14fe649d2d587e1729888c70017d32ad9d4fce3ac4e58b5d17`
- **Lean 4.36.0 Module:** [`lean/PerfectoidPurityBirationalDescent.lean`](./lean/PerfectoidPurityBirationalDescent.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies graded local-global comparison sigma_perfd^gr(R)_n = S^0_pfd(X, O_X(nL)) and ind-split left-factor cancellation.

- Verified 3 exact-Q graded section ring Hilbert sums, local-global S^0_pfd comparison, and ind-split rank monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ind_split_defect_additive, cohomological_vanishing_above_dim, and descent_square_commutativity (ALL_ZERO_BAD)
