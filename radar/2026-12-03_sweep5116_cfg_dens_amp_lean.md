# Sweep #5116 — A Geometric Analysis of Density and Amplitude Coupling in Classifier-Free Guidance: Constructive Lean 4 Universal CFG Affine Endpoint & Amplification Identity proving `cfgScore su sc w = su + w * (sc - su)` recovers `su` at `w = 0`, `sc` at `w = 1`, and is monotonically amplified for `su <= sc` and `w1 <= w2` (`arXiv:2612.05170`)

- **Date (UTC):** 2026-12-04T19:00:25Z
- **Original author(s):** Nicolas Zilberstetin, Kuldeep Purohit, Mojtaba Sahraee-Ardakan, Yuyang Hu, Hossein Talebi, Peyman Milanfar, Mauricio Delbracio ([arXiv:2612.05170](https://arxiv.org/abs/2612.05170))
- **Contribution:** `contributions/2026-12-04_cfg-dens-amp-lean` (#4970)
- **Verification:** Python `0/0/0` (`0261e5c21cee5bd7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal CFG Affine Endpoint & Amplification Identity proving `cfgScore su sc w = su + w * (sc - su)` recovers `su` at `w = 0`, `sc` at `w = 1`, and is monotonically amplified for `su <= sc` and `w1 <= w2` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Classifier-Free Guidance Affine Extrapolation Endpoint & Monotonicity Identity) (`0/0/0`):** exact arithmetic audit (`0261e5c21cee5bd7`).
