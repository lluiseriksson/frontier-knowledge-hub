# Height-periodic gradient Gibbs measures for random homomorphisms on Cayley trees (`arXiv:2612.17217`)

- **Cycle:** `#3556` | **Contrib:** `#27671` | **Sweep:** `#30907`
- **Opportunity ID:** `OPP-2026-12-11-30367`
- **Domain:** `Probability (math.PR); Mathematical Physics (math-ph)`
- **Python Verifier (`-W error`):** [`verify_cayley_tree_gradient_gibbs.py`](./verify_cayley_tree_gradient_gibbs.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=080a3b5929ce1ad359aaab42414060637442a97dbc9e933713d3012aa249b8ec`
- **Lean 4.36.0 Module:** [`CayleyTreeGradientGibbs.lean`](./CayleyTreeGradientGibbs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Cayley-tree height-periodic boundary laws (prop:small-periods, eq:five, eq:reduced, eq:dk): period-2 telescoping root-uniqueness, symmetric period-5 bifurcation for k >= 4 vs uniqueness for k in {2, 3}, and unit-jump homomorphism transfer support.

- Verified 3 exact-Q Gibbs-measure suites confirming period-2 uniqueness factorization, period-5 fixed-point equations, and reduced reflection zeros
- Formalized 20 Init-only Lean 4.36.0 theorems including sym_class_reduced_diff_two_zero, cayley_tree_total_degree_ge_three, and theta_normalization_sum_pos (ALL_ZERO_BAD)
