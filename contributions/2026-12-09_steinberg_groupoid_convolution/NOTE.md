# Self-injectivity of Steinberg Algebras (`arXiv:2612.10444`)

- **Cycle:** `#2571` | **Contrib:** `#21461` | **Sweep:** `#23692`
- **Opportunity ID:** `OPP-2026-12-09-23597`
- **Domain:** `Rings and Algebras, Etale Groupoids & Steinberg Convolution Algebras (math.RA)`
- **Python Verifier (`-W error`):** [`verify_steinberg_groupoid_convolution.py`](./verify_steinberg_groupoid_convolution.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ab77d457877166020b6b4dcf7ab3bbbd2a0a328738be118f6703c9a59c46b892`
- **Lean 4.36.0 Module:** [`lean/SteinbergGroupoidConvolution.lean`](./lean/SteinbergGroupoidConvolution.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Q[S_3] groupoid convolution associativity (f*g)*h = f*(g*h), domain/range idempotent laws, and isotropy closure.

- Verified 3 exact-Q groupoid convolution associativity over Q[S_3], domain/range idempotents, and isotropy closure checks
- Formalized 20 Init-only Lean 4.36.0 theorems including conv_term_assoc, conv_bilinear_left, and ideal_gen_dim_nonneg (ALL_ZERO_BAD)
