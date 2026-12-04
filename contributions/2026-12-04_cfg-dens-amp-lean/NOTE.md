# A Geometric Analysis of Density and Amplitude Coupling in Classifier-Free Guidance: Constructive Lean 4 Universal CFG Affine Endpoint & Amplification Identity proving `cfgScore su sc w = su + w * (sc - su)` recovers `su` at `w = 0`, `sc` at `w = 1`, and is monotonically amplified for `su <= sc` and `w1 <= w2`

- **Original Paper:** Nicolas Zilberstetin, Kuldeep Purohit, Mojtaba Sahraee-Ardakan, Yuyang Hu, Hossein Talebi, Peyman Milanfar, Mauricio Delbracio, [arXiv:2612.05170](https://arxiv.org/abs/2612.05170)
- **Date (UTC):** 2026-12-04T19:00:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0261e5c21cee5bd7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cfg_dens_amp.py`](src/verify_cfg_dens_amp.py), [`lean/CfgDensAmp.lean`](lean/CfgDensAmp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nicolas Zilberstetin, Kuldeep Purohit, Mojtaba Sahraee-Ardakan, Yuyang Hu, Hossein Talebi, Peyman Milanfar, Mauricio Delbracio ([arXiv:2612.05170](https://arxiv.org/abs/2612.05170), *A Geometric Analysis of Density and Amplitude Coupling in Classifier-Free Guidance*) study A Geometric Analysis of Density and Amplitude Coupling in Classifier-Free Guidance.

## Our Verified Contribution

1. **Universal CFG Affine Endpoint & Amplification Identity proving `cfgScore su sc w = su + w * (sc - su)` recovers `su` at `w = 0`, `sc` at `w = 1`, and is monotonically amplified for `su <= sc` and `w1 <= w2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Classifier-Free Guidance Affine Extrapolation Endpoint & Monotonicity Identity) (Python `0/0/0`, `0261e5c21cee5bd7`):** exact-Q/integer verification.
