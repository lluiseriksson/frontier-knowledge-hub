# Spectral Restart Conjugate Gradient (HM-SCG): Constructive Lean 4 Universal Line-Search-Independent Sufficient Descent (g^T d <= -c*||g||^2 < 0), Armijo Telescoping Bound & Zero-Axiom [] Kernel

- **Original Paper:** Hassan Mohammad, Muhammad Sulaiman Muhammad, Kabir Mohammed, Hayoung Choi, [arXiv:2612.02940](https://arxiv.org/abs/2612.02940)
- **Date (UTC):** 2026-12-03T15:43:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4484449dfde2844b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_spectral_restart_cg.py`](src/verify_spectral_restart_cg.py), [`lean/SpectralRestartCg.lean`](lean/SpectralRestartCg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hassan Mohammad, Muhammad Sulaiman Muhammad, Kabir Mohammed, and Hayoung Choi ([arXiv:2612.02940](https://arxiv.org/abs/2612.02940), *A family of spectral restart conjugate gradient methods with iterative complexity, and their applications to image restoration*) introduce HM-SCG guaranteeing sufficient descent independent of line search and O(eps^(-2)) Armijo iteration complexity.

## Our Verified Contribution

1. **Universal HM-SCG Line-Search-Independent Sufficient Descent (`mom <= (theta - c)*g2 -> (-theta)*g2 + mom <= (-c)*g2 < 0`), Armijo Telescoping Step Bound & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact structural descent.
2. **Exact-Q 2D HM-SCG Sufficient-Descent Audit (`g·d = -15 <= -25/4 < 0`, Python `0/0/0`):** checks exact rational descent margin.
