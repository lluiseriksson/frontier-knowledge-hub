# Multi-Key Multi-Bit LLM Watermark Recovery From Mixed-Source Text (`arXiv:2612.09627`)

- **Cycle:** `#2878` | **Contrib:** `#23643` | **Sweep:** `#26224`
- **Opportunity ID:** `OPP-2026-12-10-26129`
- **Domain:** `Cryptography & Statistical Signal Processing, Multi-Key LLM Watermarking (cs.CR)`
- **Python Verifier (`-W error`):** [`verify_llm_watermark_recovery.py`](./verify_llm_watermark_recovery.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=90b50913555509554e7d0e96eb94501f983aafc14e57a6e8a259562905bff05b`
- **Lean 4.36.0 Module:** [`LLMWatermarkRecovery.lean`](./LLMWatermarkRecovery.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact MAP majority optimality likelihood ratio 2^{2k-n} with bit error xi_5 = 17/81, effective sample size Cauchy-Schwarz N_k = 32/11 < 4, and 2^{-KL} multi-key factorization.

- Verified 3 exact-Q suites covering Binomial majority-vote MAP recovery, Cauchy-Schwarz weighted sample sizes, and multi-key token likelihood splitting
- Formalized 20 Init-only Lean 4.36.0 theorems including cauchy_schwarz_2_weights, majority_vote_signed_balance, and elbo_kl_gap_lower_bound (ALL_ZERO_BAD)
