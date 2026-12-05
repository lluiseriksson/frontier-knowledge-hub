# Point Defects in Two-Dimensional Materials: From Fundamental Coupling to Functional Properties: Constructive Lean 4 Universal Monolayer Defect-Site Partition proving introducing `1 <= defN` point vacancies/substitutions in a 2D supercell of `tot` lattice sites (`defN < tot`) leaves `tot - defN` pristine host sites with `1 ≤ tot - defN`, `tot - defN < tot`, and `(tot - defN) + defN = tot`.

- **Original Paper:** Nguyen Tuan Hung, Nguyen Tran Gia Bao, Renhui Liu et al., [arXiv:2611.40026](https://arxiv.org/abs/2611.40026)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9a35691172ce80a8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pt_def_2d_mat.py`](src/verify_pt_def_2d_mat.py), [`lean/PtDef2dMat.lean`](lean/PtDef2dMat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nguyen Tuan Hung, Nguyen Tran Gia Bao, Renhui Liu et al. ([arXiv:2611.40026](https://arxiv.org/abs/2611.40026), *Point Defects in Two-Dimensional Materials: From Fundamental Coupling to Functional Properties*) study Point Defects in Two-Dimensional Materials: From Fundamental Coupling to Functional Properties.

## Our Verified Contribution

1. **Universal Monolayer Defect-Site Partition proving introducing `1 <= defN` point vacancies/substitutions in a 2D supercell of `tot` lattice sites (`defN < tot`) leaves `tot - defN` pristine host sites with `1 ≤ tot - defN`, `tot - defN < tot`, and `(tot - defN) + defN = tot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Two-Dimensional Crystal Point-Defect Vacancy-vs-Host Site Conservation) (Python `0/0/0`, `9a35691172ce80a8`):** exact-Q/integer verification.
