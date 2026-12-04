# Sweep #5095 — Fixed-Point Smoothing for Group-Wise Quantization: Constructive Lean 4 Universal Group-Smoothing Bilinear Identity proving that scaling weights by `s` and activations by `t` over `Int` satisfies exact product scaling `(w * s) * (t * x) = (s * t) * (w * x)` (in particular invariant when `s * t = 1`) (`arXiv:2612.05140`)

- **Date (UTC):** 2026-12-04T19:00:19Z
- **Original author(s):** Ba-Thinh Lam, Tam Ngoc-Bang Nguyen, Jingyi Xu, Srijan Das, Hieu Le ([arXiv:2612.05140](https://arxiv.org/abs/2612.05140))
- **Contribution:** `contributions/2026-12-04_fxpt-smooth-grp-lean` (#4949)
- **Verification:** Python `0/0/0` (`d3484f65baa3a433`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Group-Smoothing Bilinear Identity proving that scaling weights by `s` and activations by `t` over `Int` satisfies exact product scaling `(w * s) * (t * x) = (s * t) * (w * x)` (in particular invariant when `s * t = 1`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Fixed-Point Group-Wise Quantization Smoothing Exact Bilinear-Rescaling Identity) (`0/0/0`):** exact arithmetic audit (`d3484f65baa3a433`).
