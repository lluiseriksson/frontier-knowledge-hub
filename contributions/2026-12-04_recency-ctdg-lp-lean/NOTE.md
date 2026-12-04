# Recency-Aware and Efficient Subgraph-Based Link Prediction on Continuous-Time Dynamic Graphs: Constructive Lean 4 Universal Recency-Subgraph Pruning Bound proving positive stale-interaction drops `nStale >= 1` under `nRec + nStale = nHist` guarantee `nRec < nHist`

- **Original Paper:** Matin Razaghi, Nafiseh Sadat Sajadi, Behnam Bahrak, [arXiv:2612.04371](https://arxiv.org/abs/2612.04371)
- **Date (UTC):** 2026-12-04T12:06:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c49887621b8f4a3e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_recency_ctdg_lp.py`](src/verify_recency_ctdg_lp.py), [`lean/RecencyCtdgLp.lean`](lean/RecencyCtdgLp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matin Razaghi, Nafiseh Sadat Sajadi, Behnam Bahrak ([arXiv:2612.04371](https://arxiv.org/abs/2612.04371), *Recency-Aware and Efficient Subgraph-Based Link Prediction on Continuous-Time Dynamic Graphs*) study Recency-Aware and Efficient Subgraph-Based Link Prediction on Continuous-Time Dynamic Graphs.

## Our Verified Contribution

1. **Universal Recency-Subgraph Pruning Bound proving positive stale-interaction drops `nStale >= 1` under `nRec + nStale = nHist` guarantee `nRec < nHist` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Recency-Aware Continuous-Time Dynamic Graph Subgraph Pruning Bound) (Python `0/0/0`, `c49887621b8f4a3e`):** exact-Q/integer verification.
