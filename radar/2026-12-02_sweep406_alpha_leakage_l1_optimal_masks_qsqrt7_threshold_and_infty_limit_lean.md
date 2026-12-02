# Sweep #406 — Exact Optimal Additive Masks for Binary Maximal alpha-Leakage Under L1 Budget: Q(sqrt 7) Support Threshold c_1(2)=2(10-sqrt 7)/31 & alpha->inf Limit in Lean 4 (`arXiv:2612.01418`)

- **Date (UTC):** 2026-12-02T19:50:51Z
- **Original author(s):** Joonas Pääkkönen ([arXiv:2612.01418](https://arxiv.org/abs/2612.01418))
- **Contribution:** `contributions/2026-12-02_alpha-leakage-l1-optimal-masks-qsqrt7-threshold-and-infty-limit-lean` (#389)
- **Verification:** Python `0/0/0` (`15486a6eb513421c`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact `Q(sqrt 7)` Support-Threshold Certification (`prop:threshold`):** proves birational KKT equivalence `4(t-1)^2 = 1+t^2 <=> 3t^2-8t+3=0 <=> 31c^2-40c+12=0` in Lean 4, certifies `c_1(2) in (474467/10^6, 474469/10^6)` with zero axioms, and audits exact KKT sign flip across `c_1(2)` in pure `Q(sqrt 7)`.
  - **Exact `alpha -> infinity` 3-Point Leakage Formula & `c = 2/3` Transition:** proves `G_infty = 2 - c` for `c <= 2/3` vs `2c` for `c >= 2/3` constructively in Lean 4, and verifies a 5-point mask achieving `7/5 < 8/5` at `c = 4/5`.
