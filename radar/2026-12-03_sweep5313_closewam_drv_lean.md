# Sweep #5313 — CLoSe-WAM: Closed-Loop Self-Correction for World-Action Driving Models: Constructive Lean 4 Universal Closed-Loop Drift Suppression proving that keeping per-step self-corrected lateral error `eCl < eOl` strictly below open-loop drift across `H >= 1` driving steps guarantees strictly smaller aggregate trajectory drift `H * eCl < H * eOl` (`arXiv:2612.05381`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Fengcheng Yu, Dhruv Parikh, Thang Vu, Maulik Bhatt, Yu Zeng, Junjie Ye, Igor Vasiljevic, Rowan Thomas McAllister, Charles C Ochoa, Yue Wang, Vitor Campagnolo Guizilini ([arXiv:2612.05381](https://arxiv.org/abs/2612.05381))
- **Contribution:** `contributions/2026-12-04_closewam-drv-lean` (#5149)
- **Verification:** Python `0/0/0` (`8905a9c8cd362a8a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Closed-Loop Drift Suppression proving that keeping per-step self-corrected lateral error `eCl < eOl` strictly below open-loop drift across `H >= 1` driving steps guarantees strictly smaller aggregate trajectory drift `H * eCl < H * eOl` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CLoSe-WAM Closed-Loop Driving Self-Correction Horizon-Drift Dominance) (`0/0/0`):** exact arithmetic audit (`8905a9c8cd362a8a`).
