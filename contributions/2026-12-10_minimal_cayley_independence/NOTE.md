# Minimal Cayley graphs with vanishing independence ratio and large girth (`arXiv:2612.08869`)

- **Cycle:** `#3175` | **Contrib:** `#25430` | **Sweep:** `#28301`
- **Opportunity ID:** `OPP-2026-12-10-28206`
- **Domain:** `Combinatorics / Group Theory (math.CO; math.GR)`
- **Python Verifier (`-W error`):** [`verify_minimal_cayley_independence.py`](./verify_minimal_cayley_independence.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=910ae55692ee504a18ae251b0888336a0b84f1b1fe759c21b743f3577940e1f8`
- **Lean 4.36.0 Module:** [`MinimalCayleyIndependence.lean`](./MinimalCayleyIndependence.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Hoffman orthogonal test vector norms and independence bound lem:ratio, SL_2(F_q) minimal rep dimension (q-1)/2 lem:dimension, and affine semidirect conjugation eq:conjugation.

- Verified 3 exact Cayley-spectral suites confirming C_5 Rayleigh quotient -4/3, affine matrix conjugation (E*y, I), and tight K_n Hoffman bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including hoffman_test_norm_identity, hoffman_indep_cleared, and group_order_divides (ALL_ZERO_BAD)
