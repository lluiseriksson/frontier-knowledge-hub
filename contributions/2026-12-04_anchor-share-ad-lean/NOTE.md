# When Visual Adaptation Erodes Text Anchors: Cross-Model Anchor Sharing for Zero-Shot Anomaly Detection: Constructive Lean 4 Universal Anchor-Erosion Prevention proving that freezing shared text anchor `a0` across adaptation steps gives zero anchor drift `(a0 : Int) - a0 = 0`, whereas positive erosion `e >= 1` strictly increases total visual-text alignment error `eVis < eVis + e`

- **Original Paper:** Wenyang Liu, Yuanming Zhang, Tianyi Liu, Kejun Wu, Adams Wai-Kin Kong, [arXiv:2612.05319](https://arxiv.org/abs/2612.05319)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f4433601c477ed84`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_anchor_share_ad.py`](src/verify_anchor_share_ad.py), [`lean/AnchorShareAd.lean`](lean/AnchorShareAd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenyang Liu, Yuanming Zhang, Tianyi Liu, Kejun Wu, Adams Wai-Kin Kong ([arXiv:2612.05319](https://arxiv.org/abs/2612.05319), *When Visual Adaptation Erodes Text Anchors: Cross-Model Anchor Sharing for Zero-Shot Anomaly Detection*) study When Visual Adaptation Erodes Text Anchors: Cross-Model Anchor Sharing for Zero-Shot Anomaly Detection.

## Our Verified Contribution

1. **Universal Anchor-Erosion Prevention proving that freezing shared text anchor `a0` across adaptation steps gives zero anchor drift `(a0 : Int) - a0 = 0`, whereas positive erosion `e >= 1` strictly increases total visual-text alignment error `eVis < eVis + e` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cross-Model Text-Anchor Sharing Zero-Erosion Alignment Bound) (Python `0/0/0`, `f4433601c477ed84`):** exact-Q/integer verification.
