# Rethinking Cross-View Geo-Localization: A Probabilistic Motivation: Constructive Lean 4 Universal CVGL discrepancy decomposition proving total street-to-satellite mismatch `eView + eWx` vanishes IFF both viewpoint gap (`eView = 0`) and weather/daylight appearance shift (`eWx = 0`) vanish

- **Original Paper:** Zonglin Lyu, Xiaohan Zhang, Yancheng Zhang, Guangyu Sun, Safwan Wshah, Chen Chen, [arXiv:2612.02623](https://arxiv.org/abs/2612.02623)
- **Date (UTC):** 2026-12-04T04:51:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7ad39ba9e57ba38b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cvgl_prob_wx.py`](src/verify_cvgl_prob_wx.py), [`lean/CvglProbWx.lean`](lean/CvglProbWx.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zonglin Lyu, Xiaohan Zhang, Yancheng Zhang, Guangyu Sun, Safwan Wshah, Chen Chen ([arXiv:2612.02623](https://arxiv.org/abs/2612.02623), *Rethinking Cross-View Geo-Localization: A Probabilistic Motivation*) study Rethinking Cross-View Geo-Localization: A Probabilistic Motivation.

## Our Verified Contribution

1. **Universal CVGL discrepancy decomposition proving total street-to-satellite mismatch `eView + eWx` vanishes IFF both viewpoint gap (`eView = 0`) and weather/daylight appearance shift (`eWx = 0`) vanish (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Probabilistic Cross-View Geo-Localization Viewpoint-Weather Gap Decomposition) (Python `0/0/0`, `7ad39ba9e57ba38b`):** exact-Q/integer verification.
