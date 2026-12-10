# Endpoint Hardy Inequalities on the Infinite Torus (`arXiv:2612.09005`)

- **Cycle:** `#3117` | **Contrib:** `#25007` | **Sweep:** `#27798`
- **Opportunity ID:** `OPP-2026-12-10-27703`
- **Domain:** `Functional Analysis (math.FA)`
- **Python Verifier (`-W error`):** [`verify_infinite_torus_hardy.py`](./verify_infinite_torus_hardy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1b481f81a0178e207d99ba9b4c5a74b1c31c98c1f4e3012cd7bb238d18579928`
- **Lean 4.36.0 Module:** [`InfiniteTorusHardy.lean`](./InfiniteTorusHardy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Helson trigonometric weighted l^2 inequality eq:helson, Beurling block-weight upper bound lambda_B(beta)^2 <= 1/2 eq:block-weight, and truncated generating product E_N thm:global.

- Verified 3 exact-Q infinite-torus Hardy suites confirming Parseval domination of Helson sum, block-weight spectral gap <= 1/2, and exact finite geometric product convergence
- Formalized 20 Init-only Lean 4.36.0 theorems including block_weight_nonzero_first, geometric_series_finite_telescoping, and helson_weight_denom_ge_one (ALL_ZERO_BAD)
