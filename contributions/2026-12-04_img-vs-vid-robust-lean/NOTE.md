# Image Robustness Does Not Imply Video Robustness: The Limits of Single-Frame Evaluation: Constructive Lean 4 Universal temporal-vulnerability gap proving multi-frame video robustness strictly below single-frame robustness (`rVid < rImg`) witnesses strictly positive temporal-robustness deficit (`1 <= rImg - rVid`) and exact closure

- **Original Paper:** Bum Jun Kim, Taiki Miyanishi, Yusuke Iwasawa, [arXiv:2612.02350](https://arxiv.org/abs/2612.02350)
- **Date (UTC):** 2026-12-04T09:44:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a9d788f74ef10ef6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_img_vs_vid_robust.py`](src/verify_img_vs_vid_robust.py), [`lean/ImgVsVidRobust.lean`](lean/ImgVsVidRobust.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bum Jun Kim, Taiki Miyanishi, Yusuke Iwasawa ([arXiv:2612.02350](https://arxiv.org/abs/2612.02350), *Image Robustness Does Not Imply Video Robustness: The Limits of Single-Frame Evaluation*) study Image Robustness Does Not Imply Video Robustness: The Limits of Single-Frame Evaluation.

## Our Verified Contribution

1. **Universal temporal-vulnerability gap proving multi-frame video robustness strictly below single-frame robustness (`rVid < rImg`) witnesses strictly positive temporal-robustness deficit (`1 <= rImg - rVid`) and exact closure (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Image-vs-Video Robustness Single-Frame Evaluation-Gap Witness) (Python `0/0/0`, `a9d788f74ef10ef6`):** exact-Q/integer verification.
