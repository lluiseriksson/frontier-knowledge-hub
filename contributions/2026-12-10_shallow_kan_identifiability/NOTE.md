# Global Identifiability of Shallow Kolmogorov-Arnold Networks (`arXiv:2612.09318`)

- **Cycle:** `#3008` | **Contrib:** `#24523` | **Sweep:** `#27244`
- **Opportunity ID:** `OPP-2026-12-10-27149`
- **Domain:** `Machine Learning & Approximation Theory (cs.LG; stat.ML)`
- **Python Verifier (`-W error`):** [`verify_shallow_kan.py`](./verify_shallow_kan.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=05d18a7a6345decae547c5005cb84873b174fc42e184b82f4f1bdb917203a46f`
- **Lean 4.36.0 Module:** [`ShallowKANIdentifiability.lean`](./ShallowKANIdentifiability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies shallow KAN gauge symmetry invariance eq:gauge, inner shift absorption beta_q = sum_p beta_{q,p}, Jacobian collinearity determinant phi'_p tilde_phi'_r = phi'_r tilde_phi'_p eq:m1, and 3-way third-derivative Hessian tensor scaling eq:third / eq:hess.

- Verified 3 exact-Q suites covering exact KAN gauge equivalence transformations, Jacobian rank-1 collinearity, and Hessian/third-order tensor scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including inner_gauge_sum_three, collinear_transitive, and third_deriv_tensor_invariance (ALL_ZERO_BAD)
