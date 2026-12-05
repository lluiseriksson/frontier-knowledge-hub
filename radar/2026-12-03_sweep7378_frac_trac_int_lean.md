# Sweep #7378 — Comparison of numerical schemes for integration of tractions in discrete models for fracture: Constructive Lean 4 Universal Quadrature Accuracy Gain proving multi-point facet-traction integration error `1 <= eHq` strictly lower than single-centroid quadrature error `e1` (`eHq < e1`) reduces fracture-energy error by `e1 - eHq` with `1 ≤ e1 - eHq`, `e1 - eHq < e1`, and `(e1 - eHq) + eHq = e1`. (`arXiv:2611.36554`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Monika Středulová, Gianluca Cusatis, Jan Eliáš ([arXiv:2611.36554](https://arxiv.org/abs/2611.36554))
- **Contribution:** `contributions/2026-12-04_frac-trac-int-lean` (#7116)
- **Verification:** Python `0/0/0` (`d10aa0c44e0d2bd7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Quadrature Accuracy Gain proving multi-point facet-traction integration error `1 <= eHq` strictly lower than single-centroid quadrature error `e1` (`eHq < e1`) reduces fracture-energy error by `e1 - eHq` with `1 ≤ e1 - eHq`, `e1 - eHq < e1`, and `(e1 - eHq) + eHq = e1`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Discrete-Fracture Facet-Traction Higher-Order Quadrature Error-Reduction Bound) (`0/0/0`):** exact arithmetic audit (`d10aa0c44e0d2bd7`).
