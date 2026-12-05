# Inference for the cluster jackknife instrumental variables estimator with many instruments: Constructive Lean 4 Universal Overidentification Rank Condition proving `kIV` instruments strictly exceeding `1 <= dEnd < kIV` endogenous regressors provide strictly positive overidentifying degrees of freedom `1 <= kIV - dEnd ∧ kIV - dEnd < kIV` with `dEnd + (kIV - dEnd) = kIV`.

- **Original Paper:** Jingtong Wu, Hongwei Shi, Xu Guo, [arXiv:2612.05009](https://arxiv.org/abs/2612.05009)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc509ba591011a72`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cjive_many_iv.py`](src/verify_cjive_many_iv.py), [`lean/CjiveManyIv.lean`](lean/CjiveManyIv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jingtong Wu, Hongwei Shi, Xu Guo ([arXiv:2612.05009](https://arxiv.org/abs/2612.05009), *Inference for the cluster jackknife instrumental variables estimator with many instruments*) study Inference for the cluster jackknife instrumental variables estimator with many instruments.

## Our Verified Contribution

1. **Universal Overidentification Rank Condition proving `kIV` instruments strictly exceeding `1 <= dEnd < kIV` endogenous regressors provide strictly positive overidentifying degrees of freedom `1 <= kIV - dEnd ∧ kIV - dEnd < kIV` with `dEnd + (kIV - dEnd) = kIV`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cluster Jackknife Many-Instruments Overidentification Degree Identity) (Python `0/0/0`, `bc509ba591011a72`):** exact-Q/integer verification.
