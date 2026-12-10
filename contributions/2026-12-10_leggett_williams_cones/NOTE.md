# On the choice of Leggett-Williams functionals for localization of solutions (`arXiv:2612.08731`)

- **Cycle:** `#3223` | **Contrib:** `#25478` | **Sweep:** `#28349`
- **Opportunity ID:** `OPP-2026-12-10-28254`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_leggett_williams_cones.py`](./verify_leggett_williams_cones.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=daf487f95e6c600acc37e7ddaed172e773e36b65443c9c29ba9f176b2fb34acb`
- **Lean 4.36.0 Module:** [`LeggettWilliamsCones.lean`](./LeggettWilliamsCones.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies positive linear functional Lagrange Cauchy-Schwarz/Holder excess A(g^2)A(k^2) - A(gk)^2 >= 0 l holder, discrete Jensen inequality 81/16 <= 23/4 l jensen, and product-cone annulus bounds conditia 1.

- Verified 3 exact-Q Banach-cone suites confirming exact Lagrange sum-of-squares Holder gap, discrete Jensen inequality, and coercivity annulus separation
- Formalized 20 Init-only Lean 4.36.0 theorems including lagrange_two_weight_cauchy_schwarz, product_cone_annulus_nonneg, and concave_functional_monotone (ALL_ZERO_BAD)
