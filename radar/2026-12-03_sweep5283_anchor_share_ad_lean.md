# Sweep #5283 — When Visual Adaptation Erodes Text Anchors: Cross-Model Anchor Sharing for Zero-Shot Anomaly Detection: Constructive Lean 4 Universal Anchor-Erosion Prevention proving that freezing shared text anchor `a0` across adaptation steps gives zero anchor drift `(a0 : Int) - a0 = 0`, whereas positive erosion `e >= 1` strictly increases total visual-text alignment error `eVis < eVis + e` (`arXiv:2612.05319`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Wenyang Liu, Yuanming Zhang, Tianyi Liu, Kejun Wu, Adams Wai-Kin Kong ([arXiv:2612.05319](https://arxiv.org/abs/2612.05319))
- **Contribution:** `contributions/2026-12-04_anchor-share-ad-lean` (#5119)
- **Verification:** Python `0/0/0` (`f4433601c477ed84`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Anchor-Erosion Prevention proving that freezing shared text anchor `a0` across adaptation steps gives zero anchor drift `(a0 : Int) - a0 = 0`, whereas positive erosion `e >= 1` strictly increases total visual-text alignment error `eVis < eVis + e` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Cross-Model Text-Anchor Sharing Zero-Erosion Alignment Bound) (`0/0/0`):** exact arithmetic audit (`f4433601c477ed84`).
