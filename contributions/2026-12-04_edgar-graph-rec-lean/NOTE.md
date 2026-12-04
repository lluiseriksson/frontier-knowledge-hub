# EDGAR: Experience- and Graph-Guided Recovery for Agentic Reasoning: Constructive Lean 4 Universal Graph-Recovery Solve-Rate Gain proving recovering `nRec >= 1` failed reasoning trajectories (`nBase + nRec = nPost <= nTot`) strictly lowers unsolved episodes `nTot - nPost < nTot - nBase`

- **Original Paper:** Ruiyi Yang, Du Yin, Lihuan Li, Hao Xue, Flora D. Salim, [arXiv:2612.05065](https://arxiv.org/abs/2612.05065)
- **Date (UTC):** 2026-12-04T19:00:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e3462b83ec4a8131`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_edgar_graph_rec.py`](src/verify_edgar_graph_rec.py), [`lean/EdgarGraphRec.lean`](lean/EdgarGraphRec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruiyi Yang, Du Yin, Lihuan Li, Hao Xue, Flora D. Salim ([arXiv:2612.05065](https://arxiv.org/abs/2612.05065), *EDGAR: Experience- and Graph-Guided Recovery for Agentic Reasoning*) study EDGAR: Experience- and Graph-Guided Recovery for Agentic Reasoning.

## Our Verified Contribution

1. **Universal Graph-Recovery Solve-Rate Gain proving recovering `nRec >= 1` failed reasoning trajectories (`nBase + nRec = nPost <= nTot`) strictly lowers unsolved episodes `nTot - nPost < nTot - nBase` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EDGAR Experience-and-Graph-Guided Agentic Recovery Monotonic Gain Bound) (Python `0/0/0`, `e3462b83ec4a8131`):** exact-Q/integer verification.
