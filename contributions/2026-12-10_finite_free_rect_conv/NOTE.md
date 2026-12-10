# The generalized finite free rectangular convolution preserves polynomials with all nonnegative roots (`arXiv:2612.08452`)

- **Cycle:** `#3306` | **Contrib:** `#25891` | **Sweep:** `#28877`
- **Opportunity ID:** `OPP-2026-12-10-28782`
- **Domain:** `Classical Analysis / Combinatorics / Probability (math.CA; math.CO; math.PR)`
- **Python Verifier (`-W error`):** [`verify_finite_free_rect_conv.py`](./verify_finite_free_rect_conv.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=de9edbc77b61178bc192d288074bf2c31f8820bf366c666b781be4eb911a5eee`
- **Lean 4.36.0 Module:** [`FiniteFreeRectConv.lean`](./FiniteFreeRectConv.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Chu-Vandermonde normalization J^{r,s}_beta(1) = (beta)_{r+s}/((beta)_r (beta)_s) (eq:CV), degree-2 rectangular convolution preservation of positive discriminant & nonnegative root Vieta signs (thm:main, eq:def), and disjoint matching kernel 5/8 > 0 (thm:Hstable).

- Verified 3 exact-Q finite-free probability suites confirming Chu-Vandermonde hypergeometric identities, degree-2 nonnegative root preservation, and disjoint matching kernels
- Formalized 20 Init-only Lean 4.36.0 theorems including am_gm_two_roots, quadratic_discriminant_nonneg, and falling_three_step (ALL_ZERO_BAD)
