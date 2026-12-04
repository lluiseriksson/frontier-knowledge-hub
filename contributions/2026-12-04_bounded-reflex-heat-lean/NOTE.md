# Bounded Reflexes Below the Policy: Robust Grasping with Less Motor Heat: Constructive Lean 4 Universal motor-heating dominance proving capping reflex current strictly below peak current (`iRef < iMax`) with positive winding resistance (`1 <= R`) strictly cuts quadratic Joule heat dissipation (`iRef * iRef * R < iMax * iMax * R`)

- **Original Paper:** Zhaohui Yang, Baoyi Huang, [arXiv:2612.00981](https://arxiv.org/abs/2612.00981)
- **Date (UTC):** 2026-12-04T12:05:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4ff5ff302460564f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bounded_reflex_heat.py`](src/verify_bounded_reflex_heat.py), [`lean/BoundedReflexHeat.lean`](lean/BoundedReflexHeat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhaohui Yang, Baoyi Huang ([arXiv:2612.00981](https://arxiv.org/abs/2612.00981), *Bounded Reflexes Below the Policy: Robust Grasping with Less Motor Heat*) study Bounded Reflexes Below the Policy: Robust Grasping with Less Motor Heat.

## Our Verified Contribution

1. **Universal motor-heating dominance proving capping reflex current strictly below peak current (`iRef < iMax`) with positive winding resistance (`1 <= R`) strictly cuts quadratic Joule heat dissipation (`iRef * iRef * R < iMax * iMax * R`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bounded-Reflex Grasping Motor Joule-Heat Quadratic Dominance) (Python `0/0/0`, `4ff5ff302460564f`):** exact-Q/integer verification.
