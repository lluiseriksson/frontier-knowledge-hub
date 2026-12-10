# The One-Phase Problem: Nondegeneracy and Uniqueness of Two-Ended Solutions (`arXiv:2612.09595`)

- **Cycle:** `#2889` | **Contrib:** `#23654` | **Sweep:** `#26235`
- **Opportunity ID:** `OPP-2026-12-10-26140`
- **Domain:** `Partial Differential Equations & Free Boundary Problems (math.AP)`
- **Python Verifier (`-W error`):** [`verify_one_phase_jacobi.py`](./verify_one_phase_jacobi.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6ec03130e0a3c97933f2742831ec06efd4321869a7a36d0c712113f2fc937ac`
- **Lean 4.36.0 Module:** [`OnePhaseJacobiNondegeneracy.lean`](./OnePhaseJacobiNondegeneracy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Bernoulli scaling Jacobi generator Z = u - X.grad u preserving harmonicity Delta(Z) = 0 on degree-2 and degree-3 harmonic polynomials, exact 4D Pythagorean unit gradients, and n >= 3 catenoid decay exponents.

- Verified 3 exact-Q/symbolic suites covering Delta(u) = 0 => Delta(u - X.grad u) = 0 in R^4, homogeneous Euler flips, and unit-slope gradient normalization (1/3, 2/3, 2/3, 0)
- Formalized 20 Init-only Lean 4.36.0 theorems including laplacian_dilation_commutator, euler_homog_deg2_z_flip, and dimension_three_decay_neg (ALL_ZERO_BAD)
