# Sweep #6919 — Point Defects in Two-Dimensional Materials: From Fundamental Coupling to Functional Properties: Constructive Lean 4 Universal Monolayer Defect-Site Partition proving introducing `1 <= defN` point vacancies/substitutions in a 2D supercell of `tot` lattice sites (`defN < tot`) leaves `tot - defN` pristine host sites with `1 ≤ tot - defN`, `tot - defN < tot`, and `(tot - defN) + defN = tot`. (`arXiv:2611.40026`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Nguyen Tuan Hung, Nguyen Tran Gia Bao, Renhui Liu et al. ([arXiv:2611.40026](https://arxiv.org/abs/2611.40026))
- **Contribution:** `contributions/2026-12-04_pt-def-2d-mat-lean` (#6658)
- **Verification:** Python `0/0/0` (`9a35691172ce80a8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Monolayer Defect-Site Partition proving introducing `1 <= defN` point vacancies/substitutions in a 2D supercell of `tot` lattice sites (`defN < tot`) leaves `tot - defN` pristine host sites with `1 ≤ tot - defN`, `tot - defN < tot`, and `(tot - defN) + defN = tot`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Two-Dimensional Crystal Point-Defect Vacancy-vs-Host Site Conservation) (`0/0/0`):** exact arithmetic audit (`9a35691172ce80a8`).
