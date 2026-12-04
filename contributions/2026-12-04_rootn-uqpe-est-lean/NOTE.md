# Root-$n$ Asymptotically Normal Estimation of Unconditional Quantile Partial Effects: Constructive Lean 4 Universal `root-n` sample-size scaling identity proving halving standard error (doubling `root-n` precision `s -> 2 * s`) requires exact fourfold sample size (`(2 * s) * (2 * s) = 4 * (s * s)`)

- **Original Paper:** Ryutah Kato, Yuya Sasaki, [arXiv:2612.00350](https://arxiv.org/abs/2612.00350)
- **Date (UTC):** 2026-12-04T07:17:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1459309d1ba405cb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rootn_uqpe_est.py`](src/verify_rootn_uqpe_est.py), [`lean/RootnUqpeEst.lean`](lean/RootnUqpeEst.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ryutah Kato, Yuya Sasaki ([arXiv:2612.00350](https://arxiv.org/abs/2612.00350), *Root-$n$ Asymptotically Normal Estimation of Unconditional Quantile Partial Effects*) study Root-$n$ Asymptotically Normal Estimation of Unconditional Quantile Partial Effects.

## Our Verified Contribution

1. **Universal `root-n` sample-size scaling identity proving halving standard error (doubling `root-n` precision `s -> 2 * s`) requires exact fourfold sample size (`(2 * s) * (2 * s) = 4 * (s * s)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Root-n Unconditional Quantile Partial-Effect Precision-Quadrupling Identity) (Python `0/0/0`, `1459309d1ba405cb`):** exact-Q/integer verification.
