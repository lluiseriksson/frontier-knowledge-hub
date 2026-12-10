# Sweep #28859 — XFLT: Exploring Techniques for Generating Cross Lingual Factually Grounded Long Text (`arXiv:2612.08513`, Cycle #3288)

- **Date:** 2026-12-10
- **Paper:** *XFLT: Exploring Techniques for Generating Cross Lingual Factually Grounded Long Text*, `arXiv:2612.08513` (`Computation and Language (cs.CL)`)
- **Contribution:** [#25873 — `contributions/2026-12-10_xflt_factual_grounding/NOTE.md`](../contributions/2026-12-10_xflt_factual_grounding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28764` | **Verifier SHA-256:** `4aab8d852950e5834b5590c84350462df0c77c5f54ffbe690dc5ce33d6a65daf`
- **Verification:** **CLEAN PASS** — `python -W error verify_xflt_factual_grounding.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true XfltFactualGrounding.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q cross-lingual grounding suites confirming entailment precision 13/16, clipped multiset recall 13/17, and H*A = G^2 recall mean identity
- Formalized 20 Init-only Lean 4.36.0 theorems including am_gm_two_terms, clipped_ngram_count_le, and entailment_precision_le_denom (ALL_ZERO_BAD)
