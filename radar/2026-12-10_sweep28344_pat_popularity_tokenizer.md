# Sweep #28344 — PAT: Popularity-Aware Tokenization for Generative Recommendation (`arXiv:2612.08742`, Cycle #3218)

- **Date:** 2026-12-10
- **Paper:** *PAT: Popularity-Aware Tokenization for Generative Recommendation*, `arXiv:2612.08742` (`Information Retrieval (cs.IR)`)
- **Contribution:** [#25473 — `contributions/2026-12-10_pat_popularity_tokenizer/NOTE.md`](../contributions/2026-12-10_pat_popularity_tokenizer/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28249` | **Verifier SHA-256:** `4bc28824744298f6d560db67c486f77a6e230a1a08c0d0ab44cbc9494be9024b`
- **Verification:** **CLEAN PASS** — `python -W error verify_pat_popularity_tokenizer.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PatPopularityTokenizer.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q generative recommendation suites confirming mass conservation = 20, EMA simplex invariance, and exact RQ telescoping reconstruction
- Formalized 20 Init-only Lean 4.36.0 theorems including ema_convex_sum_invariant, rq_residual_telescoping, and tokenizer_total_loss_add (ALL_ZERO_BAD)
