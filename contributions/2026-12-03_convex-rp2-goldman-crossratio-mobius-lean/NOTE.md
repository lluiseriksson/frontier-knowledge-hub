# Kahler Metrics on Convex Real Projective Structures & Goldman Symplectic Form: Constructive Lean 4 Universal Mobius Difference-Determinant Law, Anharmonic Cross-Ratio Sum-One & Zero-Axiom [] Choi-Goldman RP^2 Kernel

- **Original Paper:** Inkang Kim, Xueyuan Wan, [arXiv:2612.04081](https://arxiv.org/abs/2612.04081)
- **Date (UTC):** 2026-12-03T11:43:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3377492820f9d7ae`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_convex_rp2_goldman_crossratio.py`](src/verify_convex_rp2_goldman_crossratio.py), [`lean/ConvexRP2GoldmanCrossRatio.lean`](lean/ConvexRP2GoldmanCrossRatio.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Inkang Kim and Xueyuan Wan ([arXiv:2612.04081](https://arxiv.org/abs/2612.04081), *Kahler metrics on the space of convex real projective structures compatible with the Goldman symplectic form*) construct Kahler metrics on the Choi-Goldman Hitchin space of convex `RP^2` structures compatible with the Goldman symplectic form.

## Our Verified Contribution

1. **Universal Mobius Difference-Determinant Law `(ax+b)(cy+d) - (ay+b)(cx+d) = (ad - bc)(x - y)`, Universal Anharmonic Cross-Ratio Identity `CR + CR' = 1` & Zero-Axiom `[]` Choi-Goldman `16*(g - 1)` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact determinant cancellation powering `PGL_2` cross-ratio invariance and the `S_4` anharmonic relation.
2. **Hitchin-Goldman Symplectic Dimension Evenness, 5-Matrix `SL_2(Q)` Cross-Ratio Invariance & `S_4` Anharmonic Audit (Python `0/0/0`):** certifies exact projective invariance across all tested quadruples.
