# COMICA: A System for Collaborative Multimodal Iteration in Computer-Aided Design: Constructive Lean 4 Universal CAD-Iteration Accounting proving proposed parametric edits `nTot` split into accepted commits `nAcc` and revised iterations `nRev` (`nAcc + nRev = nTot`) satisfy `nAcc <= nTot ∧ nTot - nAcc = nRev`

- **Original Paper:** Tao Wu, Yan Li, William P McCarthy, Guangyu Zhao, Runhao Li, Yewen Pu, [arXiv:2612.05143](https://arxiv.org/abs/2612.05143)
- **Date (UTC):** 2026-12-04T19:00:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ed8dc06b5c5b64f4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_comica_cad_iter.py`](src/verify_comica_cad_iter.py), [`lean/ComicaCadIter.lean`](lean/ComicaCadIter.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tao Wu, Yan Li, William P McCarthy, Guangyu Zhao, Runhao Li, Yewen Pu ([arXiv:2612.05143](https://arxiv.org/abs/2612.05143), *COMICA: A System for Collaborative Multimodal Iteration in Computer-Aided Design*) study COMICA: A System for Collaborative Multimodal Iteration in Computer-Aided Design.

## Our Verified Contribution

1. **Universal CAD-Iteration Accounting proving proposed parametric edits `nTot` split into accepted commits `nAcc` and revised iterations `nRev` (`nAcc + nRev = nTot`) satisfy `nAcc <= nTot ∧ nTot - nAcc = nRev` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (COMICA Collaborative Multimodal CAD Iteration Edit-Commit Conservation) (Python `0/0/0`, `ed8dc06b5c5b64f4`):** exact-Q/integer verification.
