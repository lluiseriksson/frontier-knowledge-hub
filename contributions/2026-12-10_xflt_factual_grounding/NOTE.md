# XFLT: Exploring Techniques for Generating Cross Lingual Factually Grounded Long Text (`arXiv:2612.08513`)

- **Cycle:** `#3288` | **Contrib:** `#25873` | **Sweep:** `#28859`
- **Opportunity ID:** `OPP-2026-12-10-28764`
- **Domain:** `Computation and Language (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_xflt_factual_grounding.py`](./verify_xflt_factual_grounding.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4aab8d852950e5834b5590c84350462df0c77c5f54ffbe690dc5ce33d6a65daf`
- **Lean 4.36.0 Module:** [`XfltFactualGrounding.lean`](./XfltFactualGrounding.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cross-lingual entailment precision EP^n = 13/16 in [0, 1] (eq:EP), clipped-count entailment recall ER(t) = 13/17 in [0, 1] (eq:ER_t), and harmonic-geometric-arithmetic mean bracket H*A == G^2 (eq:ER).

- Verified 3 exact-Q cross-lingual grounding suites confirming entailment precision 13/16, clipped multiset recall 13/17, and H*A = G^2 recall mean identity
- Formalized 20 Init-only Lean 4.36.0 theorems including am_gm_two_terms, clipped_ngram_count_le, and entailment_precision_le_denom (ALL_ZERO_BAD)
