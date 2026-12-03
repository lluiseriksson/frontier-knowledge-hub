# Material vs Spatial Flow Rules for Growth & Remodeling: Constructive Lean 4 Universal Pull-Back Metric Positivity & Congruence Injectivity (F != 0), Universal Kroner Elastic-Growth Volume Ratio & Zero-Axiom [] Continuum Kernel

- **Original Paper:** Giulio Lucci, Paola Nardinocchi, Stefano Turzi, [arXiv:2612.03964](https://arxiv.org/abs/2612.03964)
- **Date (UTC):** 2026-12-03T13:00:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`71d6f3b425a29f22`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_growth_remodeling_pullback.py`](src/verify_growth_remodeling_pullback.py), [`lean/GrowthRemodelingPullback.lean`](lean/GrowthRemodelingPullback.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Giulio Lucci, Paola Nardinocchi, and Stefano Turzi ([arXiv:2612.03964](https://arxiv.org/abs/2612.03964), *Bridging material and spatial formulations of flow rules for growth and remodeling*) establish equivalence conditions between Lagrangian (material) and Eulerian (spatial) intrinsic-metric flow rules via pull-back and push-forward operators.

## Our Verified Contribution

1. **Universal Pull-Back Metric Positivity & Injectivity (`F != 0, G1 > 0 -> 0 < F^2*G1` and `F^2*G1 = F^2*G2 <-> G1 = G2`), Universal Kroner Elastic-Growth Volume Ratio Positivity & Monotonicity (`0 < Je*Jg1 < Je*Jg2`) & Zero-Axiom `[]` Continuum Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively pull-back equivalence and multiplicative growth volume scaling.
2. **Pull-Back/Push-Forward Roundtrip (`F=3/2`) & 2D Kroner `det(Fe*Fg) = det(Fe)*det(Fg) = 3` Audit (Python `0/0/0`):** certifies exact rational continuum-mechanics identities.
