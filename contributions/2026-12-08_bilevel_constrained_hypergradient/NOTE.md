# Gradient descent algorithm for lower-level constrained bilevel optimisation (`arXiv:2612.11217`)

- **Cycle:** `#1978` | **Contrib:** `#18489` | **Sweep:** `#19985`
- **Opportunity ID:** `OPP-2026-12-08-20015`
- **Domain:** `Optimization, Control & Constrained Bilevel Learning (math.OC)`
- **Python Verifier (`-W error`):** [`verify_bilevel_constrained_hypergradient.py`](./verify_bilevel_constrained_hypergradient.py) — `CHECKS=19`, `OVERALL: ALL PASS`, `CERT_SHA256=11133f7d0deca78360f05735e6b10ac4e5b81dfbea3cd97e141520abe84501be`
- **Lean 4.36.0 Module:** [`lean/BilevelConstrainedHypergradient.lean`](./lean/BilevelConstrainedHypergradient.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives generalized Clarke hypergradients h(x, A) = dx f - A_x^T A_y^{-T} dy f, submultiplicative inverse-matrix stability, and O(1/T) strongly semismooth descent.

- Verified 19 exact-Q Dempe-Dutta piecewise KKT hypergradients (4x - 2), 3x3 inverse-perturbation norm bounds, and NCP min(a,b)=0 laws
- Formalized 20 Init-only Lean 4.36.0 theorems including dempeDuttaGrad_pos_above_one, hypergrad1D_neg_ax, and gdStepMargin_pos (ALL_ZERO_BAD)
