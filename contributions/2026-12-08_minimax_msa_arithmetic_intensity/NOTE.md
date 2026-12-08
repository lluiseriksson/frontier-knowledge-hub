# MiniMax-M4: Scaling Model Intelligence Under Compute Constraints (`arXiv:2612.11484`)

- **Cycle:** `#2121` | **Contrib:** `#18787` | **Sweep:** `#20573`
- **Opportunity ID:** `OPP-2026-12-08-20603`
- **Domain:** `LLM Attention Roofline & Arithmetic Intensity (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_minimax_msa_arithmetic_intensity.py`](./verify_minimax_msa_arithmetic_intensity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=843e953ddc9efe6399142cd6dab301273c99fdb26336492b1582602d27c044aa`
- **Lean 4.36.0 Module:** [`lean/MinimaxMsaArithmeticIntensity.lean`](./lean/MinimaxMsaArithmeticIntensity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact MMA FLOP factorization F_MMA = 2 N_exp (d_k + d_v) and GQA roofline cap 2G(d_k + d_v) / s_KV.

- Verified 3 exact-Q GQA FLOP/exponent/IO balance configurations confirming exact FLOP-to-IO roofline ceiling
- Formalized 20 Init-only Lean 4.36.0 theorems including fMma_factor, nExp_gqa, and fMma_le_gqa_cap (ALL_ZERO_BAD)
