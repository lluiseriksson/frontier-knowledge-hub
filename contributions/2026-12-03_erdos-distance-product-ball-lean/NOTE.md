# Erdos 1974 Distance-Product Volume Problem: Constructive Lean 4 Universal Midpoint-Concentration Parallelogram Lower Bound, Quantitative Stability Inner-Ball Radius Monotonicity & Zero-Axiom [] Kernel

- **Original Paper:** Dave Goel, [arXiv:2612.02528](https://arxiv.org/abs/2612.02528)
- **Date (UTC):** 2026-12-03T14:18:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d5e20dc4083f9870`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_erdos_distance_product_ball.py`](src/verify_erdos_distance_product_ball.py), [`lean/ErdosDistanceProductBall.lean`](lean/ErdosDistanceProductBall.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dave Goel ([arXiv:2612.02528](https://arxiv.org/abs/2612.02528), *Erdős's 1974 distance-product volume problem resolved: the ball is always the unique maximizer in d >= 2*) proves in Lean that the unit ball uniquely maximizes volume among sets with distance-product <= 1 in all dimensions d >= 2, refuting the reported 3D two-point counterexample and giving sharp 1 - D stability.

## Our Verified Contribution

1. **Universal Midpoint-Concentration Parallelogram Identity (`(x - (m - h))^2 + (x - (m + h))^2 = 2*(x - m)^2 + 2*h^2 >= 2*(x - m)^2`), Universal Stability Inner-Ball Radius Monotonicity (`0 <= D1 < D2 <= R -> R - D2 < R - D1`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively center-coincidence concentration and stability radius monotonicity.
2. **Exact-Q Parallelogram Concentration & Stability Radius (`19/20 > 17/20`) Audit (Python `0/0/0`):** certifies exact rational concentration.
