# Beware of Sharp Minima: Loss Landscape Geometry Predicts the Generalizability of Hydrological Models: Constructive Lean 4 Universal quadratic loss-perturbation dominance proving smaller Hessian curvature (`hFlat < hSharp`) strictly bounds parameter-shift excess loss (`hFlat * (d * d) < hSharp * (d * d)`) for any nonzero perturbation `1 <= d`

- **Original Paper:** Max Nghiem Lee, Joseph Janssen, Ching-Yao Lai, [arXiv:2612.01073](https://arxiv.org/abs/2612.01073)
- **Date (UTC):** 2026-12-04T07:17:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`67fbbff40f2f4196`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sharp_minima_hydro.py`](src/verify_sharp_minima_hydro.py), [`lean/SharpMinimaHydro.lean`](lean/SharpMinimaHydro.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Max Nghiem Lee, Joseph Janssen, Ching-Yao Lai ([arXiv:2612.01073](https://arxiv.org/abs/2612.01073), *Beware of Sharp Minima: Loss Landscape Geometry Predicts the Generalizability of Hydrological Models*) study Beware of Sharp Minima: Loss Landscape Geometry Predicts the Generalizability of Hydrological Models.

## Our Verified Contribution

1. **Universal quadratic loss-perturbation dominance proving smaller Hessian curvature (`hFlat < hSharp`) strictly bounds parameter-shift excess loss (`hFlat * (d * d) < hSharp * (d * d)`) for any nonzero perturbation `1 <= d` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hydrological Loss-Landscape Flat-vs-Sharp Curvature Perturbation Bound) (Python `0/0/0`, `67fbbff40f2f4196`):** exact-Q/integer verification.
