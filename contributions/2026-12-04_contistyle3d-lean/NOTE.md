# ContiStyle3D: Continuous Reference-Guided 3D Stylization with Texture-Color Control: Constructive Lean 4 Universal Continuous-Style Convex Sandwich proving interpolating base 3D appearance `c0` and target style `c1` (`c0 <= c1`) at strength `alpha <= den` stays strictly bounded `den * c0 <= (den - alpha) * c0 + alpha * c1 <= den * c1`

- **Original Paper:** Kangneng Zhou, Tao Wu, Linxuan Li, Yang Cheng, Haixin Liu, Weikun Liu, Jie Zhang, Kai Wang, Yaxing Wang, [arXiv:2612.05511](https://arxiv.org/abs/2612.05511)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9285f04e6ed898df`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_contistyle3d.py`](src/verify_contistyle3d.py), [`lean/Contistyle3d.lean`](lean/Contistyle3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kangneng Zhou, Tao Wu, Linxuan Li, Yang Cheng, Haixin Liu, Weikun Liu, Jie Zhang, Kai Wang, Yaxing Wang ([arXiv:2612.05511](https://arxiv.org/abs/2612.05511), *ContiStyle3D: Continuous Reference-Guided 3D Stylization with Texture-Color Control*) study ContiStyle3D: Continuous Reference-Guided 3D Stylization with Texture-Color Control.

## Our Verified Contribution

1. **Universal Continuous-Style Convex Sandwich proving interpolating base 3D appearance `c0` and target style `c1` (`c0 <= c1`) at strength `alpha <= den` stays strictly bounded `den * c0 <= (den - alpha) * c0 + alpha * c1 <= den * c1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ContiStyle3D Continuous Reference-Guided Texture-Color Convex Interpolation Bound) (Python `0/0/0`, `9285f04e6ed898df`):** exact-Q/integer verification.
