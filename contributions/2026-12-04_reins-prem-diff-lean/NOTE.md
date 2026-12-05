# Optimal Reinsurance Premium Differentiation with Endogenous Classification among Competing Insurers: Constructive Lean 4 Universal Risk-Transfer Conservation proving positive ceded exposure `1 <= rCed` strictly lowers insurer retained risk below gross exposure `rRet < rRet + rCed` with exact ceded amount `rCed`

- **Original Paper:** Ruimeng Hu, Byungdoo Kong, [arXiv:2612.04902](https://arxiv.org/abs/2612.04902)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f27caedc04e1666e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_reins_prem_diff.py`](src/verify_reins_prem_diff.py), [`lean/ReinsPremDiff.lean`](lean/ReinsPremDiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruimeng Hu, Byungdoo Kong ([arXiv:2612.04902](https://arxiv.org/abs/2612.04902), *Optimal Reinsurance Premium Differentiation with Endogenous Classification among Competing Insurers*) study Optimal Reinsurance Premium Differentiation with Endogenous Classification among Competing Insurers.

## Our Verified Contribution

1. **Universal Risk-Transfer Conservation proving positive ceded exposure `1 <= rCed` strictly lowers insurer retained risk below gross exposure `rRet < rRet + rCed` with exact ceded amount `rCed` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Optimal Reinsurance Ceded-vs-Retained Risk Conservation) (Python `0/0/0`, `f27caedc04e1666e`):** exact-Q/integer verification.
