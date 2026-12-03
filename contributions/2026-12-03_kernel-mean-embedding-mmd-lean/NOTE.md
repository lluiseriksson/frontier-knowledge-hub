# Kernel Mean Embeddings & Universal Fourier Families: Constructive Lean 4 Universal Bochner-Fourier MMD PSD Quadratic Identity, Universal RKHS Integral-Control Bound |E_P[f]-E_Q[f]| <= ||f||_H * MMD & Zero-Axiom [] Pythagorean Kernel

- **Original Paper:** Matteo Pegoraro, [arXiv:2612.02715](https://arxiv.org/abs/2612.02715)
- **Date (UTC):** 2026-12-03T12:59:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d4f08386b54ab2a8`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_kernel_mean_embedding_mmd.py`](src/verify_kernel_mean_embedding_mmd.py), [`lean/KernelMeanEmbeddingMMD.lean`](lean/KernelMeanEmbeddingMMD.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matteo Pegoraro ([arXiv:2612.02715](https://arxiv.org/abs/2612.02715), *Kernel mean embeddings: universal Fourier families with sharp inverse bounds*) establishes sharp forward and inverse bounds controlling integral differences via Fourier kernel mean embeddings.

## Our Verified Contribution

1. **Universal Bochner-Fourier Kernel MMD PSD Quadratic Identity `w^T K w = (sum w_i c_i)^2 + (sum w_i s_i)^2 >= 0`, Universal RKHS Integral-Control Bound `(E_P[f] - E_Q[f])^2 <= ||f||_H^2 * MMD^2(P, Q)` (via Exact Lagrange Remainder) & Zero-Axiom `[]` Pythagorean Unit-Circle MMD Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively positive-definiteness and sharp RKHS integral control.
2. **4-Point Pythagorean Fourier Gram Matrix, 3-Measure MMD Quadratic Audit & RKHS Integral Control Audit (Python `0/0/0`):** certifies exact rational kernel-embedding identities.
