# PAT: Popularity-Aware Tokenization for Generative Recommendation (`arXiv:2612.08742`)

- **Cycle:** `#3218` | **Contrib:** `#25473` | **Sweep:** `#28344`
- **Opportunity ID:** `OPP-2026-12-10-28249`
- **Domain:** `Information Retrieval (cs.IR)`
- **Python Verifier (`-W error`):** [`verify_pat_popularity_tokenizer.py`](./verify_pat_popularity_tokenizer.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4bc28824744298f6d560db67c486f77a6e230a1a08c0d0ab44cbc9494be9024b`
- **Lean 4.36.0 Module:** [`PatPopularityTokenizer.lean`](./PatPopularityTokenizer.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies codebook token popularity conservation eq:token-popularity-mass, EMA simplex stability eq:pat-ema, residual quantization telescoping eq:rq-step, and Fair-alpha@K tail exposure.

- Verified 3 exact-Q generative recommendation suites confirming mass conservation = 20, EMA simplex invariance, and exact RQ telescoping reconstruction
- Formalized 20 Init-only Lean 4.36.0 theorems including ema_convex_sum_invariant, rq_residual_telescoping, and tokenizer_total_loss_add (ALL_ZERO_BAD)
