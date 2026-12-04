# A PAC Theory of Post-Training: Feasibility, Compounding, and Internalization: Constructive Lean 4 Universal multi-stage PAC union bound proving if three post-training stages satisfy `e1 + e2 + e3 <= eps` and total error satisfies `eTot <= e1 + e2 + e3`, then end-to-end risk stays strictly within target budget (`eTot <= eps`)

- **Original Paper:** Nam H. Le, [arXiv:2612.02327](https://arxiv.org/abs/2612.02327)
- **Date (UTC):** 2026-12-04T09:44:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`498994108a59f458`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pac_posttrain_th.py`](src/verify_pac_posttrain_th.py), [`lean/PacPosttrainTh.lean`](lean/PacPosttrainTh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nam H. Le ([arXiv:2612.02327](https://arxiv.org/abs/2612.02327), *A PAC Theory of Post-Training: Feasibility, Compounding, and Internalization*) study A PAC Theory of Post-Training: Feasibility, Compounding, and Internalization.

## Our Verified Contribution

1. **Universal multi-stage PAC union bound proving if three post-training stages satisfy `e1 + e2 + e3 <= eps` and total error satisfies `eTot <= e1 + e2 + e3`, then end-to-end risk stays strictly within target budget (`eTot <= eps`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PAC Post-Training Three-Stage Compounding-Error Subadditivity Bound) (Python `0/0/0`, `498994108a59f458`):** exact-Q/integer verification.
