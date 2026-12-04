# Sweep #4328 — Uncertainty-Aware Modality Fusion for Unaligned RGB-T Salient Object Detection: Constructive Lean 4 Universal RGB-T fusion enclosure proving uncertainty-weighted mixing of RGB saliency `sLo` and thermal saliency `sHi` (`sLo <= sHi`) stays strictly enclosed in `[(w1 + w2) * sLo, (w1 + w2) * sHi]` (`arXiv:2612.00898`)

- **Date (UTC):** 2026-12-04T12:05:35Z
- **Original author(s):** Mianzhao Wang, Fan Shi, Xu Cheng, Chen Jia, Shengyong Chen ([arXiv:2612.00898](https://arxiv.org/abs/2612.00898))
- **Contribution:** `contributions/2026-12-04_rgbt-uncert-fuse-lean` (#4225)
- **Verification:** Python `0/0/0` (`d232853177657202`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal RGB-T fusion enclosure proving uncertainty-weighted mixing of RGB saliency `sLo` and thermal saliency `sHi` (`sLo <= sHi`) stays strictly enclosed in `[(w1 + w2) * sLo, (w1 + w2) * sHi]` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Unaligned RGB-T Uncertainty-Aware Convex Fusion Enclosure) (`0/0/0`):** exact arithmetic audit (`d232853177657202`).
