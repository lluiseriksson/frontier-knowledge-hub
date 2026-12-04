# Sweep #5383 — ContiStyle3D: Continuous Reference-Guided 3D Stylization with Texture-Color Control: Constructive Lean 4 Universal Continuous-Style Convex Sandwich proving interpolating base 3D appearance `c0` and target style `c1` (`c0 <= c1`) at strength `alpha <= den` stays strictly bounded `den * c0 <= (den - alpha) * c0 + alpha * c1 <= den * c1` (`arXiv:2612.05511`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Kangneng Zhou, Tao Wu, Linxuan Li, Yang Cheng, Haixin Liu, Weikun Liu, Jie Zhang, Kai Wang, Yaxing Wang ([arXiv:2612.05511](https://arxiv.org/abs/2612.05511))
- **Contribution:** `contributions/2026-12-04_contistyle3d-lean` (#5219)
- **Verification:** Python `0/0/0` (`9285f04e6ed898df`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Continuous-Style Convex Sandwich proving interpolating base 3D appearance `c0` and target style `c1` (`c0 <= c1`) at strength `alpha <= den` stays strictly bounded `den * c0 <= (den - alpha) * c0 + alpha * c1 <= den * c1` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ContiStyle3D Continuous Reference-Guided Texture-Color Convex Interpolation Bound) (`0/0/0`):** exact arithmetic audit (`9285f04e6ed898df`).
