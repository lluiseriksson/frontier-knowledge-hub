# Comparison of numerical schemes for integration of tractions in discrete models for fracture: Constructive Lean 4 Universal Quadrature Accuracy Gain proving multi-point facet-traction integration error `1 <= eHq` strictly lower than single-centroid quadrature error `e1` (`eHq < e1`) reduces fracture-energy error by `e1 - eHq` with `1 ≤ e1 - eHq`, `e1 - eHq < e1`, and `(e1 - eHq) + eHq = e1`.

- **Original Paper:** Monika Středulová, Gianluca Cusatis, Jan Eliáš, [arXiv:2611.36554](https://arxiv.org/abs/2611.36554)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d10aa0c44e0d2bd7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_frac_trac_int.py`](src/verify_frac_trac_int.py), [`lean/FracTracInt.lean`](lean/FracTracInt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Monika Středulová, Gianluca Cusatis, Jan Eliáš ([arXiv:2611.36554](https://arxiv.org/abs/2611.36554), *Comparison of numerical schemes for integration of tractions in discrete models for fracture*) study Comparison of numerical schemes for integration of tractions in discrete models for fracture.

## Our Verified Contribution

1. **Universal Quadrature Accuracy Gain proving multi-point facet-traction integration error `1 <= eHq` strictly lower than single-centroid quadrature error `e1` (`eHq < e1`) reduces fracture-energy error by `e1 - eHq` with `1 ≤ e1 - eHq`, `e1 - eHq < e1`, and `(e1 - eHq) + eHq = e1`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Discrete-Fracture Facet-Traction Higher-Order Quadrature Error-Reduction Bound) (Python `0/0/0`, `d10aa0c44e0d2bd7`):** exact-Q/integer verification.
