# CLoSe-WAM: Closed-Loop Self-Correction for World-Action Driving Models: Constructive Lean 4 Universal Closed-Loop Drift Suppression proving that keeping per-step self-corrected lateral error `eCl < eOl` strictly below open-loop drift across `H >= 1` driving steps guarantees strictly smaller aggregate trajectory drift `H * eCl < H * eOl`

- **Original Paper:** Fengcheng Yu, Dhruv Parikh, Thang Vu, Maulik Bhatt, Yu Zeng, Junjie Ye, Igor Vasiljevic, Rowan Thomas McAllister, Charles C Ochoa, Yue Wang, Vitor Campagnolo Guizilini, [arXiv:2612.05381](https://arxiv.org/abs/2612.05381)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8905a9c8cd362a8a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_closewam_drv.py`](src/verify_closewam_drv.py), [`lean/ClosewamDrv.lean`](lean/ClosewamDrv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fengcheng Yu, Dhruv Parikh, Thang Vu, Maulik Bhatt, Yu Zeng, Junjie Ye, Igor Vasiljevic, Rowan Thomas McAllister, Charles C Ochoa, Yue Wang, Vitor Campagnolo Guizilini ([arXiv:2612.05381](https://arxiv.org/abs/2612.05381), *CLoSe-WAM: Closed-Loop Self-Correction for World-Action Driving Models*) study CLoSe-WAM: Closed-Loop Self-Correction for World-Action Driving Models.

## Our Verified Contribution

1. **Universal Closed-Loop Drift Suppression proving that keeping per-step self-corrected lateral error `eCl < eOl` strictly below open-loop drift across `H >= 1` driving steps guarantees strictly smaller aggregate trajectory drift `H * eCl < H * eOl` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CLoSe-WAM Closed-Loop Driving Self-Correction Horizon-Drift Dominance) (Python `0/0/0`, `8905a9c8cd362a8a`):** exact-Q/integer verification.
