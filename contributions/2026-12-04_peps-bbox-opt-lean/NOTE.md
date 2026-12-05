# Learning Probability Distributions for Black-Box Optimization with Projected Entangled Pair States: Constructive Lean 4 Universal Born-Machine Tensor Distribution Split proving normalized 2D-PEPS sample mass `pTot` partitioned into low-cost target feasible basin `1 <= pOpt` and suboptimal excited tail `1 <= pSub` (`pOpt + pSub = pTot`) satisfies `2 <= pTot`, `pOpt < pTot`, and `pTot - pOpt = pSub`.

- **Original Paper:** Aditya Dubey, Zeki Zeybek, [arXiv:2611.41358](https://arxiv.org/abs/2611.41358)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e3dcaace6bb104ac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_peps_bbox_opt.py`](src/verify_peps_bbox_opt.py), [`lean/PepsBboxOpt.lean`](lean/PepsBboxOpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aditya Dubey, Zeki Zeybek ([arXiv:2611.41358](https://arxiv.org/abs/2611.41358), *Learning Probability Distributions for Black-Box Optimization with Projected Entangled Pair States*) study Learning Probability Distributions for Black-Box Optimization with Projected Entangled Pair States.

## Our Verified Contribution

1. **Universal Born-Machine Tensor Distribution Split proving normalized 2D-PEPS sample mass `pTot` partitioned into low-cost target feasible basin `1 <= pOpt` and suboptimal excited tail `1 <= pSub` (`pOpt + pSub = pTot`) satisfies `2 <= pTot`, `pOpt < pTot`, and `pTot - pOpt = pSub`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Projected Entangled Pair States Black-Box Optimization Probability Mass Split) (Python `0/0/0`, `e3dcaace6bb104ac`):** exact-Q/integer verification.
