# Intersection Measures & Their Minkowski Problems: Constructive Lean 4 Universal Homogeneous Scaling Monotonicity (Degrees 2 & 3), Universal Chord-Integral Quadratic Jensen Identity & Zero-Axiom [] Kernel

- **Original Paper:** Xinfa Meng, Dongmeng Xi, Deane Yang, Gaoyong Zhang, [arXiv:2612.03201](https://arxiv.org/abs/2612.03201)
- **Date (UTC):** 2026-12-03T14:18:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`79a9577f33928af0`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_intersection_measure_minkowski.py`](src/verify_intersection_measure_minkowski.py), [`lean/IntersectionMeasureMinkowski.lean`](lean/IntersectionMeasureMinkowski.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinfa Meng, Dongmeng Xi, Deane Yang, and Gaoyong Zhang ([arXiv:2612.03201](https://arxiv.org/abs/2612.03201), *Intersection Measures and Their Minkowski Problems*) introduce intersection measures of convex bodies generalizing chord and Aleksandrov--Fenchel--Jessen area measures, derive variational formulas, and solve their Minkowski problems.

## Our Verified Contribution

1. **Universal Intersection-Measure Homogeneous Scaling Monotonicity (`0 < l1 < l2 -> mu*l1^2 < mu*l2^2` and `mu*l1^3 < mu*l2^3`), Universal Chord-Integral Quadratic Jensen Inequality (`2*(c1^2+c2^2) - (c1+c2)^2 = (c1-c2)^2 >= 0`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively homogeneous dilation monotonicity and exact quadratic chord convexity.
2. **Exact-Q Degree-2/3 Scaling & Chord-Jensen Gap (`9/4`) Audit (Python `0/0/0`):** certifies exact rational intersection-measure scaling.
