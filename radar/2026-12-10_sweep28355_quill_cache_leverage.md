# Sweep #28355 — QUILL: Query-Induced Readout Leverage for Long-Context Cache Eviction (`arXiv:2612.08713`, Cycle #3229)

- **Date:** 2026-12-10
- **Paper:** *QUILL: Query-Induced Readout Leverage for Long-Context Cache Eviction*, `arXiv:2612.08713` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25484 — `contributions/2026-12-10_quill_cache_leverage/NOTE.md`](../contributions/2026-12-10_quill_cache_leverage/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28260` | **Verifier SHA-256:** `82ef99aa8a4baffbde9428ddfd1f8e3eeeb9cf5d8cd34a9d285989652ece1f0a`
- **Verification:** **CLEAN PASS** — `python -W error verify_quill_cache_leverage.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuillCacheLeverage.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q KV-cache eviction suites confirming ridge leverage complement, Schur complement atypicality 9/5, and bounded attention readout energy
- Formalized 20 Init-only Lean 4.36.0 theorems including readout_leverage_bound, schur_complement_gram_det, and ridge_leverage_complement (ALL_ZERO_BAD)
