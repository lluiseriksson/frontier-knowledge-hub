# DeepTensorMoment: adaptive local representations for fast universal interatomic potentials: Constructive Lean 4 Universal Adaptive-Moment Compression proving selecting `1 <= dAd` local tensor-moment channels out of full basis `dFull` (`dAd < dFull`) skips `dFull - dAd` channels with `1 ≤ dFull - dAd`, `dFull - dAd < dFull`, and `(dFull - dAd) + dAd = dFull`.

- **Original Paper:** Xin Chen, Lifang Wang, Xingyu Gao et al., [arXiv:2611.40243](https://arxiv.org/abs/2611.40243)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9cb5c2ebca96145f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_deeptens_mom.py`](src/verify_deeptens_mom.py), [`lean/DeeptensMom.lean`](lean/DeeptensMom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xin Chen, Lifang Wang, Xingyu Gao et al. ([arXiv:2611.40243](https://arxiv.org/abs/2611.40243), *DeepTensorMoment: adaptive local representations for fast universal interatomic potentials*) study DeepTensorMoment: adaptive local representations for fast universal interatomic potentials.

## Our Verified Contribution

1. **Universal Adaptive-Moment Compression proving selecting `1 <= dAd` local tensor-moment channels out of full basis `dFull` (`dAd < dFull`) skips `dFull - dAd` channels with `1 ≤ dFull - dAd`, `dFull - dAd < dFull`, and `(dFull - dAd) + dAd = dFull`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DeepTensorMoment Adaptive Local-Descriptor Channel-Reduction Identity) (Python `0/0/0`, `9cb5c2ebca96145f`):** exact-Q/integer verification.
