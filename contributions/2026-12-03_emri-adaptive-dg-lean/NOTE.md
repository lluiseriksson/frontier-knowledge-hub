# Grid-Adaptive Discontinuous Galerkin EMRI Simulation: Constructive Lean 4 Universal Binary-Tree AMR Exponential Compression Induction (2L+1 < 2^L for L>=4), Universal Orthogonal Multiwavelet Parseval Energy & Zero-Axiom [] L=6 Kernel

- **Original Paper:** Jin-Bao Zhu, Chao-Wan-Zhen Wang, Tieguang Zi, Guo-Qing Huang, Fu-Wen Shu, [arXiv:2612.03841](https://arxiv.org/abs/2612.03841)
- **Date (UTC):** 2026-12-03T12:59:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0d88e8cba8afc7c0`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_emri_adaptive_dg.py`](src/verify_emri_adaptive_dg.py), [`lean/EmriAdaptiveDg.lean`](lean/EmriAdaptiveDg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jin-Bao Zhu, Chao-Wan-Zhen Wang, Tieguang Zi, Guo-Qing Huang, and Fu-Wen Shu ([arXiv:2612.03841](https://arxiv.org/abs/2612.03841), *Grid-adaptive simulation of extreme mass-ratio inspirals with a discontinuous Galerkin scheme*) combine binary-tree Alpert multiwavelets with time-domain DG for ~4.5x EMRI speedup.

## Our Verified Contribution

1. **Universal Binary-Tree AMR Exponential Compression Induction (`2*(k+4) + 1 < 2^(k+4)` for all `k : Nat`), Universal Multiwavelet Parseval Energy Conservation `(a+b)^2 + (a-b)^2 = 2*(a^2 + b^2)` & Zero-Axiom `[]` `L=6` (`64/13 > 4.5x`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exponential mesh compression and lossless detail energy.
2. **Depth `L=4..9` AMR Cell-Count Compression (`64/13 > 4.5x` at `L=6`, `512/19` at `L=9`) & Parseval Audit (Python `0/0/0`):** certifies exact rational compression ratios.
