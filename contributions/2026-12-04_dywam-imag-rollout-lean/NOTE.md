# DyWAM: World Action Models with Imagination Dynamics for Efficient Robotic Manipulation: Constructive Lean 4 Universal imagination-rollout savings proving offloading `1 <= nImag` trajectory steps into learned imagination dynamics keeps real-robot queries strictly below total horizon (`nReal < nImag + nReal`)

- **Original Paper:** Haotian Zheng, Evan Zhang, Haoyuan Chen, Yue Su, Weidong Tang, Bin Xu, [arXiv:2612.01719](https://arxiv.org/abs/2612.01719)
- **Date (UTC):** 2026-12-04T09:44:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`40118baba72c9d06`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dywam_imag_rollout.py`](src/verify_dywam_imag_rollout.py), [`lean/DywamImagRollout.lean`](lean/DywamImagRollout.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haotian Zheng, Evan Zhang, Haoyuan Chen, Yue Su, Weidong Tang, Bin Xu ([arXiv:2612.01719](https://arxiv.org/abs/2612.01719), *DyWAM: World Action Models with Imagination Dynamics for Efficient Robotic Manipulation*) study DyWAM: World Action Models with Imagination Dynamics for Efficient Robotic Manipulation.

## Our Verified Contribution

1. **Universal imagination-rollout savings proving offloading `1 <= nImag` trajectory steps into learned imagination dynamics keeps real-robot queries strictly below total horizon (`nReal < nImag + nReal`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DyWAM Imagination-vs-Real Rollout Step Conservation) (Python `0/0/0`, `40118baba72c9d06`):** exact-Q/integer verification.
