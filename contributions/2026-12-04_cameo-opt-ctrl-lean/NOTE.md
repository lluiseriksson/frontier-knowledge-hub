# CAMEO: Context-Aware Multimodal End-to-End Optimal Control: Constructive Lean 4 Universal LQR-Style Quadratic Stage-Cost Non-Negativity proving that for non-negative state weight `q >= 0` and control weight `r >= 0` over any signed state/input `(x, u : Int)`, stage cost `q*(x*x) + r*(u*u)` is non-negative and dominates state cost `q*(x*x)`

- **Original Paper:** Tianyu Zhou, Zihao Liang, Zehui Lu, Shunan Yin, Shaoshuai Mou, [arXiv:2612.05069](https://arxiv.org/abs/2612.05069)
- **Date (UTC):** 2026-12-04T19:00:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e76f46fe94bf6880`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cameo_opt_ctrl.py`](src/verify_cameo_opt_ctrl.py), [`lean/CameoOptCtrl.lean`](lean/CameoOptCtrl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tianyu Zhou, Zihao Liang, Zehui Lu, Shunan Yin, Shaoshuai Mou ([arXiv:2612.05069](https://arxiv.org/abs/2612.05069), *CAMEO: Context-Aware Multimodal End-to-End Optimal Control*) study CAMEO: Context-Aware Multimodal End-to-End Optimal Control.

## Our Verified Contribution

1. **Universal LQR-Style Quadratic Stage-Cost Non-Negativity proving that for non-negative state weight `q >= 0` and control weight `r >= 0` over any signed state/input `(x, u : Int)`, stage cost `q*(x*x) + r*(u*u)` is non-negative and dominates state cost `q*(x*x)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CAMEO Multimodal End-to-End Optimal-Control Stage-Cost Positivity Bound) (Python `0/0/0`, `e76f46fe94bf6880`):** exact-Q/integer verification.
