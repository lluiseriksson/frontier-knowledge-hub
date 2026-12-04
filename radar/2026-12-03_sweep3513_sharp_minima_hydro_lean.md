# Sweep #3513 — Beware of Sharp Minima: Loss Landscape Geometry Predicts the Generalizability of Hydrological Models: Constructive Lean 4 Universal quadratic loss-perturbation dominance proving smaller Hessian curvature (`hFlat < hSharp`) strictly bounds parameter-shift excess loss (`hFlat * (d * d) < hSharp * (d * d)`) for any nonzero perturbation `1 <= d` (`arXiv:2612.01073`)

- **Date (UTC):** 2026-12-04T07:17:15Z
- **Original author(s):** Max Nghiem Lee, Joseph Janssen, Ching-Yao Lai ([arXiv:2612.01073](https://arxiv.org/abs/2612.01073))
- **Contribution:** `contributions/2026-12-03_sharp-minima-hydro-lean` (#3412)
- **Verification:** Python `0/0/0` (`67fbbff40f2f4196`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal quadratic loss-perturbation dominance proving smaller Hessian curvature (`hFlat < hSharp`) strictly bounds parameter-shift excess loss (`hFlat * (d * d) < hSharp * (d * d)`) for any nonzero perturbation `1 <= d` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Hydrological Loss-Landscape Flat-vs-Sharp Curvature Perturbation Bound) (`0/0/0`):** exact arithmetic audit (`67fbbff40f2f4196`).
