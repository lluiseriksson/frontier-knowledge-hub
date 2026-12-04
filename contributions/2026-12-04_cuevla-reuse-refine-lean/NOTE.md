# CUE-VLA: Adaptive Reuse and Grounded Refinement for Efficient and Reliable Manipulation: Constructive Lean 4 Universal adaptive-reuse speedup proving reusing cached features on `1 <= nRe` steps at lower cost (`cRe < cFull`) strictly cuts total VLA compute (`nRe * cRe + nRef * cFull < (nRe + nRef) * cFull`)

- **Original Paper:** Yi An, Ziling Zhang, Zijue He, Jingtang Zhou, Yujia Sun, Qing Gao, [arXiv:2612.01383](https://arxiv.org/abs/2612.01383)
- **Date (UTC):** 2026-12-04T09:45:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`86cbca3082462b9c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cuevla_reuse_refine.py`](src/verify_cuevla_reuse_refine.py), [`lean/CuevlaReuseRefine.lean`](lean/CuevlaReuseRefine.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yi An, Ziling Zhang, Zijue He, Jingtang Zhou, Yujia Sun, Qing Gao ([arXiv:2612.01383](https://arxiv.org/abs/2612.01383), *CUE-VLA: Adaptive Reuse and Grounded Refinement for Efficient and Reliable Manipulation*) study CUE-VLA: Adaptive Reuse and Grounded Refinement for Efficient and Reliable Manipulation.

## Our Verified Contribution

1. **Universal adaptive-reuse speedup proving reusing cached features on `1 <= nRe` steps at lower cost (`cRe < cFull`) strictly cuts total VLA compute (`nRe * cRe + nRef * cFull < (nRe + nRef) * cFull`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CUE-VLA Adaptive Reuse & Grounded-Refinement Compute Dominance) (Python `0/0/0`, `86cbca3082462b9c`):** exact-Q/integer verification.
