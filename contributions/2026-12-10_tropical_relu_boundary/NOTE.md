# Tropical Boundary Complexity of Deep ReLU Binary Classifiers (`arXiv:2612.08594`)

- **Cycle:** `#3261` | **Contrib:** `#25516` | **Sweep:** `#28387`
- **Opportunity ID:** `OPP-2026-12-10-28292`
- **Domain:** `Machine Learning (cs.LG; stat.ML)`
- **Python Verifier (`-W error`):** [`verify_tropical_relu_boundary.py`](./verify_tropical_relu_boundary.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6829d57d0f60dfc015b7026a5c4a4883507ccce8dc156bfd3f5448be59785761`
- **Lean 4.36.0 Module:** [`TropicalReluBoundary.lean`](./TropicalReluBoundary.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies tropical boundary generator identities beta_1 - beta_2 == B_1 - B_2 and beta_1 + beta_2 == |B_1| + |B_2| (eq:G_def, eq:G2_def), uniform scaling C_L = 8*(1+1/pi)*(sigma_w^2/2)^L (cor:uniform), and exact ReLU decision boundary x = 4/3 (eq:boundary).

- Verified 3 exact-Q tropical ReLU complexity suites confirming positive/negative weight-generator splits, depth-invariant He scaling, and exact boundary zero-locus x = 4/3
- Formalized 20 Init-only Lean 4.36.0 theorems including generator_beta_difference, generator_beta_abs_sum, and generator_frobenius_nonneg (ALL_ZERO_BAD)
