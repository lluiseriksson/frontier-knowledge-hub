# Sweep #23692 — Self-injectivity of Steinberg Algebras (`arXiv:2612.10444`, Cycle #2571)

- **Date:** 2026-12-09
- **Paper:** *Self-injectivity of Steinberg Algebras*, `arXiv:2612.10444` (`Rings and Algebras, Etale Groupoids & Steinberg Convolution Algebras (math.RA)`)
- **Contribution:** [#21461 — `contributions/2026-12-09_steinberg_groupoid_convolution/NOTE.md`](../contributions/2026-12-09_steinberg_groupoid_convolution/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23597` | **Verifier SHA-256:** `ab77d457877166020b6b4dcf7ab3bbbd2a0a328738be118f6703c9a59c46b892`
- **Verification:** **CLEAN PASS** — `python -W error verify_steinberg_groupoid_convolution.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SteinbergGroupoidConvolution.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q groupoid convolution associativity over Q[S_3], domain/range idempotents, and isotropy closure checks
- Formalized 20 Init-only Lean 4.36.0 theorems including conv_term_assoc, conv_bilinear_left, and ideal_gen_dim_nonneg (ALL_ZERO_BAD)
