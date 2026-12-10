# Sweep #26224 — Multi-Key Multi-Bit LLM Watermark Recovery From Mixed-Source Text (`arXiv:2612.09627`, Cycle #2878)

- **Date:** 2026-12-10
- **Paper:** *Multi-Key Multi-Bit LLM Watermark Recovery From Mixed-Source Text*, `arXiv:2612.09627` (`Cryptography & Statistical Signal Processing, Multi-Key LLM Watermarking (cs.CR)`)
- **Contribution:** [#23643 — `contributions/2026-12-10_llm_watermark_multi_key_recovery/NOTE.md`](../contributions/2026-12-10_llm_watermark_multi_key_recovery/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26129` | **Verifier SHA-256:** `90b50913555509554e7d0e96eb94501f983aafc14e57a6e8a259562905bff05b`
- **Verification:** **CLEAN PASS** — `python -W error verify_llm_watermark_recovery.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LLMWatermarkRecovery.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Binomial majority-vote MAP recovery, Cauchy-Schwarz weighted sample sizes, and multi-key token likelihood splitting
- Formalized 20 Init-only Lean 4.36.0 theorems including cauchy_schwarz_2_weights, majority_vote_signed_balance, and elbo_kl_gap_lower_bound (ALL_ZERO_BAD)
