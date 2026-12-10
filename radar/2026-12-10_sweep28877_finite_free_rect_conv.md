# Sweep #28877 — The generalized finite free rectangular convolution preserves polynomials with all nonnegative roots (`arXiv:2612.08452`, Cycle #3306)

- **Date:** 2026-12-10
- **Paper:** *The generalized finite free rectangular convolution preserves polynomials with all nonnegative roots*, `arXiv:2612.08452` (`Classical Analysis / Combinatorics / Probability (math.CA; math.CO; math.PR)`)
- **Contribution:** [#25891 — `contributions/2026-12-10_finite_free_rect_conv/NOTE.md`](../contributions/2026-12-10_finite_free_rect_conv/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28782` | **Verifier SHA-256:** `de9edbc77b61178bc192d288074bf2c31f8820bf366c666b781be4eb911a5eee`
- **Verification:** **CLEAN PASS** — `python -W error verify_finite_free_rect_conv.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FiniteFreeRectConv.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q finite-free probability suites confirming Chu-Vandermonde hypergeometric identities, degree-2 nonnegative root preservation, and disjoint matching kernels
- Formalized 20 Init-only Lean 4.36.0 theorems including am_gm_two_roots, quadratic_discriminant_nonneg, and falling_three_step (ALL_ZERO_BAD)
