# Sweep #6909 — DeepTensorMoment: adaptive local representations for fast universal interatomic potentials: Constructive Lean 4 Universal Adaptive-Moment Compression proving selecting `1 <= dAd` local tensor-moment channels out of full basis `dFull` (`dAd < dFull`) skips `dFull - dAd` channels with `1 ≤ dFull - dAd`, `dFull - dAd < dFull`, and `(dFull - dAd) + dAd = dFull`. (`arXiv:2611.40243`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Xin Chen, Lifang Wang, Xingyu Gao et al. ([arXiv:2611.40243](https://arxiv.org/abs/2611.40243))
- **Contribution:** `contributions/2026-12-04_deeptens-mom-lean` (#6648)
- **Verification:** Python `0/0/0` (`9cb5c2ebca96145f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Adaptive-Moment Compression proving selecting `1 <= dAd` local tensor-moment channels out of full basis `dFull` (`dAd < dFull`) skips `dFull - dAd` channels with `1 ≤ dFull - dAd`, `dFull - dAd < dFull`, and `(dFull - dAd) + dAd = dFull`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (DeepTensorMoment Adaptive Local-Descriptor Channel-Reduction Identity) (`0/0/0`):** exact arithmetic audit (`9cb5c2ebca96145f`).
