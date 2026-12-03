# SPAR: Sparse-space Poisoning Attack on Retrieval-Augmented Generation Systems: Constructive Lean 4 Universal top-`k` RAG retrieval-integrity theorem (`kp + kc = k`)

- **Original Paper:** Qingyuan Zheng, Min Ren, Saihui Hou, Huijia Wu, Weidong Liu et al., [arXiv:2612.00859](https://arxiv.org/abs/2612.00859)
- **Date (UTC):** 2026-12-03T22:41:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b10e1c0f5940a60d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spar_rag_pois.py`](src/verify_spar_rag_pois.py), [`lean/SparRagPois.lean`](lean/SparRagPois.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qingyuan Zheng, Min Ren, Saihui Hou, Huijia Wu, Weidong Liu et al. ([arXiv:2612.00859](https://arxiv.org/abs/2612.00859), *SPAR: Sparse-space Poisoning Attack on Retrieval-Augmented Generation Systems*) study SPAR: Sparse-space Poisoning Attack on Retrieval-Augmented Generation Systems.

## Our Verified Contribution

1. **Universal top-`k` RAG retrieval-integrity theorem (`kp + kc = k`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`SPAR` Sparse-Space RAG Poisoning: Top-`k` Clean-Majority Characterization) (Python `0/0/0`, `b10e1c0f5940a60d`):** exact-Q/integer verification.
