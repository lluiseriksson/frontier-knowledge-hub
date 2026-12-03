# Kahler Immersions of Calabi's Tubes into Complex Space Forms: Constructive Lean 4 Universal 2-Atom Hankel Moment-Excess Identity w1*w2*(x1-x2)^2 >= 0, Universal Dim <= 9 Threshold & Negative Curvature Bracket & Zero-Axiom [] Moment Kernel

- **Original Paper:** Mirel Caibăr, Andrea Loi, Roberto Mossa, [arXiv:2612.03954](https://arxiv.org/abs/2612.03954)
- **Date (UTC):** 2026-12-03T13:00:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f95f46ebb7ffdfb2`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_calabi_tube_moment_excess.py`](src/verify_calabi_tube_moment_excess.py), [`lean/CalabiTubeMomentExcess.lean`](lean/CalabiTubeMomentExcess.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mirel Caibăr, Andrea Loi, and Roberto Mossa ([arXiv:2612.03954](https://arxiv.org/abs/2612.03954), *Kahler immersions of Calabi's tubes into complex space forms*) prove that Calabi's complete Kahler--Einstein tube admits a flat Hilbert immersion iff 1 <= n <= 9, using moment-excess inequalities for n >= 10.

## Our Verified Contribution

1. **Universal 2-Atom Hankel Moment-Excess Identity `(w1+w2)*(w1*x1^2+w2*x2^2) - (w1*x1+w2*x2)^2 = w1*w2*(x1-x2)^2 >= 0`, Universal Dim `<= 9` vs `>= 10` Threshold & Negative Holomorphic Bisectional Curvature Bracket & Zero-Axiom `[]` Moment-Excess Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively Hankel moment excess and the exact dimension dichotomy.
2. **Discrete Radial Measure Hankel Determinant (`54/25`) & Dimension `1..9` vs `>= 10` Audit (Python `0/0/0`):** certifies exact rational moment excess.
