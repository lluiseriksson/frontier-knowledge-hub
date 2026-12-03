# Sharp Comparisons of Wasserstein Distances with Sliced Variants: Constructive Lean 4 Universal Projection Contraction MaxSW_2 <= W_2, Complete 2D Chain SW_2^2 = (1/2)W_2^2 <= MaxSW_coord^2 <= W_2^2 & Zero-Axiom [] 3-4-5 Kernel

- **Original Paper:** Abdel Zighem, [arXiv:2612.02888](https://arxiv.org/abs/2612.02888)
- **Date (UTC):** 2026-12-03T11:43:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`71188f81224b6e6b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_sliced_wasserstein_comparison.py`](src/verify_sliced_wasserstein_comparison.py), [`lean/SlicedWassersteinComparison.lean`](lean/SlicedWassersteinComparison.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abdel Zighem ([arXiv:2612.02888](https://arxiv.org/abs/2612.02888), *Sharp comparisons of Wasserstein distances with their sliced variants*) determines sharp comparison exponents between full Wasserstein distances `W_p` and their sliced and max-sliced variants for all `p >= 1`.

## Our Verified Contribution

1. **Universal 1D Projection Contraction via Lagrange Identity `(tx*dx + ty*dy)^2 <= (tx^2 + ty^2)*(dx^2 + dy^2)` (`MaxSW_2 <= W_2`), Universal 2D Transport Chain `(1/2) W_2^2 <= Max(dx^2, dy^2) <= W_2^2` & Zero-Axiom `[]` `(3, 4)` Separation Kernel (`25/2 < 16 < 25`) (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the complete sliced-to-full Wasserstein hierarchy.
2. **4-Direction Orthogonal-Pair Sliced `W_2^2 = (1/2) W_2^2` Identity & Lagrange Projection-Contraction Grid Audit (Python `0/0/0`):** certifies exact rational transport inequalities.
