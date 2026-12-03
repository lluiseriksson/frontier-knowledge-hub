# Intrinsic Interleaving Distance on Rectangle-Decomposable Persistence Modules: Constructive Lean 4 Universal 1D Persistence Interleaving Symmetry, Nonnegativity & Reflexivity + Zero-Axiom [] Regime-Switch Kernel

- **Original Paper:** Mujtaba Ali, Tom Needham, [arXiv:2612.04235](https://arxiv.org/abs/2612.04235)
- **Date (UTC):** 2026-12-03T11:43:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`45d0e0759fe0dbc4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_interleaving_distance_rectangles.py`](src/verify_interleaving_distance_rectangles.py), [`lean/InterleavingDistanceRectangles.lean`](lean/InterleavingDistanceRectangles.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mujtaba Ali and Tom Needham ([arXiv:2612.04235](https://arxiv.org/abs/2612.04235), *Intrinsic Interleaving Distance on the Space of Rectangle-Decomposable Persistence Modules*) study the intrinsic metric geometry of the interleaving distance on multiparameter rectangle-decomposable persistence modules.

## Our Verified Contribution

1. **Universal 1D Persistence-Interval Bottleneck/Interleaving Symmetry `d_I(I, J) = d_I(J, I)`, Nonnegativity `0 <= d_I(I, J)`, Reflexivity `d_I(I, I) = 0` & Zero-Axiom `[]` Match-vs-Vanish Regime-Switch Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively all metric axioms of the closed-form persistence interleaving distance.
2. **1D Interval & 2D Rectangle Persistence Metric Symmetry, Triangle Inequality & Geodesic Midpoint Audit (Python `0/0/0`):** certifies exact rectangle-module interleaving distances across matched and diagonal-vanishing regimes.
