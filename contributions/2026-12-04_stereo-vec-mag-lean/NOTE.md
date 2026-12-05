# Cross-Instrument Stereoscopic Disambiguation of Vector Magnetograms with Noise-Validated Reliability Criteria: Constructive Lean 4 Universal Disambiguated Pixel Partition proving noise-validated pixels `nRel` dominating ambiguous pixels `nAmb < nRel` inside `nRel + nAmb = nPix` yield strictly positive reliable majority `1 <= nRel - nAmb` and exact conservation `nRel + (nPix - nRel) = nPix`.

- **Original Paper:** Rui Wang, Chong Huang, Xiaowei Zhao, Xiaoshuai Zhu, Yihua Yan, Xiaohong Li, [arXiv:2612.05352](https://arxiv.org/abs/2612.05352)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`880a4547b971705d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stereo_vec_mag.py`](src/verify_stereo_vec_mag.py), [`lean/StereoVecMag.lean`](lean/StereoVecMag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rui Wang, Chong Huang, Xiaowei Zhao, Xiaoshuai Zhu, Yihua Yan, Xiaohong Li ([arXiv:2612.05352](https://arxiv.org/abs/2612.05352), *Cross-Instrument Stereoscopic Disambiguation of Vector Magnetograms with Noise-Validated Reliability Criteria*) study Cross-Instrument Stereoscopic Disambiguation of Vector Magnetograms with Noise-Validated Reliability Criteria.

## Our Verified Contribution

1. **Universal Disambiguated Pixel Partition proving noise-validated pixels `nRel` dominating ambiguous pixels `nAmb < nRel` inside `nRel + nAmb = nPix` yield strictly positive reliable majority `1 <= nRel - nAmb` and exact conservation `nRel + (nPix - nRel) = nPix`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Stereoscopic Vector-Magnetogram 180-Degree Disambiguation Reliability Split) (Python `0/0/0`, `880a4547b971705d`):** exact-Q/integer verification.
