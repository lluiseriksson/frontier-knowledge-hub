# Long-term dynamics of a class of stochastic two-strain epidemic models with two-stage vaccination: Constructive Lean 4 Universal Constructive Exhaustive & Pairwise-Disjoint 3-Regime Threshold Partition

- **Original Paper:** Hong Qiu, Jiaxue Fu, [arXiv:2612.01042](https://arxiv.org/abs/2612.01042)
- **Date (UTC):** 2026-12-03T17:03:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f652dd46ed850c17`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_two_strain_vacc_trich.py`](src/verify_two_strain_vacc_trich.py), [`lean/TwoStrainVaccTrich.lean`](lean/TwoStrainVaccTrich.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hong Qiu, Jiaxue Fu ([arXiv:2612.01042](https://arxiv.org/abs/2612.01042), *Long-term dynamics of a class of stochastic two-strain epidemic models with two-stage vaccination*) classify long-term persistence and extinction of a stochastic two-strain vaccination epidemic model into three regimes via thresholds lambda_1, lambda_phi, lambda_{1|phi}.

## Our Verified Contribution

1. **Universal Constructive Exhaustive & Pairwise-Disjoint 3-Regime Threshold Partition (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact 8-Octant Threshold Sign-Partition Audit (Python `0/0/0`, `f652dd46ed850c17`):** exact-Q/integer verification.
