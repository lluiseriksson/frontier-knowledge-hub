# PERA: Polarity-Aware Example Retrieval-Augmented Framework for Peer Review Rebuttal Generation (`arXiv:2612.10478`)

- **Cycle:** `#2563` | **Contrib:** `#21453` | **Sweep:** `#23684`
- **Opportunity ID:** `OPP-2026-12-09-23589`
- **Domain:** `Retrieval-Augmented Generation & Polarity Similarity Bounds (cs.AI, cs.CL)`
- **Python Verifier (`-W error`):** [`verify_polarity_pattern_retrieval.py`](./verify_polarity_pattern_retrieval.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4e9b07794d46f7d260ba6edb7a22bf6b8ad4bf9b8b673621f15ca2115e50bb48`
- **Lean 4.36.0 Module:** [`lean/PolarityPatternRetrieval.lean`](./lean/PolarityPatternRetrieval.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies binary polarity partition a_p + r_p = n_p, symmetric similarity bounds 0 <= sim_pattern <= 1, and semantic Cauchy-Schwarz ratio <= 1.

- Verified 3 exact-Q polarity similarity bounds, same-length branch equivalence over all pairs, and Cauchy-Schwarz cosine ratio checks
- Formalized 20 Init-only Lean 4.36.0 theorems including polarity_partition_sum, polarity_self_sim, and pattern_split_bound (ALL_ZERO_BAD)
