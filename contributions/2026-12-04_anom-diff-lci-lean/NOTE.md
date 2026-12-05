# Local conditional information in anomalous diffusion beyond second-order statistics: A masked generative measurement: Constructive Lean 4 Universal Masked-Trajectory Context Split proving masking `1 <= msk` trajectory steps out of length `n` (`msk < n`) leaves `n - msk` conditioning steps with `1 ≤ n - msk`, `n - msk < n`, and `(n - msk) + msk = n`.

- **Original Paper:** Yu Zhang, Zihan Huang, [arXiv:2611.37503](https://arxiv.org/abs/2611.37503)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f91e12319f7792f1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_anom_diff_lci.py`](src/verify_anom_diff_lci.py), [`lean/AnomDiffLci.lean`](lean/AnomDiffLci.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu Zhang, Zihan Huang ([arXiv:2611.37503](https://arxiv.org/abs/2611.37503), *Local conditional information in anomalous diffusion beyond second-order statistics: A masked generative measurement*) study Local conditional information in anomalous diffusion beyond second-order statistics: A masked generative measurement.

## Our Verified Contribution

1. **Universal Masked-Trajectory Context Split proving masking `1 <= msk` trajectory steps out of length `n` (`msk < n`) leaves `n - msk` conditioning steps with `1 ≤ n - msk`, `n - msk < n`, and `(n - msk) + msk = n`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Anomalous-Diffusion Masked-Trajectory Conditional-Information Partition) (Python `0/0/0`, `f91e12319f7792f1`):** exact-Q/integer verification.
