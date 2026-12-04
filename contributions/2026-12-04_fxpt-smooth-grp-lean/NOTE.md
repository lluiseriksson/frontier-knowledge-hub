# Fixed-Point Smoothing for Group-Wise Quantization: Constructive Lean 4 Universal Group-Smoothing Bilinear Identity proving that scaling weights by `s` and activations by `t` over `Int` satisfies exact product scaling `(w * s) * (t * x) = (s * t) * (w * x)` (in particular invariant when `s * t = 1`)

- **Original Paper:** Ba-Thinh Lam, Tam Ngoc-Bang Nguyen, Jingyi Xu, Srijan Das, Hieu Le, [arXiv:2612.05140](https://arxiv.org/abs/2612.05140)
- **Date (UTC):** 2026-12-04T19:00:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d3484f65baa3a433`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fxpt_smooth_grp.py`](src/verify_fxpt_smooth_grp.py), [`lean/FxptSmoothGrp.lean`](lean/FxptSmoothGrp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ba-Thinh Lam, Tam Ngoc-Bang Nguyen, Jingyi Xu, Srijan Das, Hieu Le ([arXiv:2612.05140](https://arxiv.org/abs/2612.05140), *Fixed-Point Smoothing for Group-Wise Quantization*) study Fixed-Point Smoothing for Group-Wise Quantization.

## Our Verified Contribution

1. **Universal Group-Smoothing Bilinear Identity proving that scaling weights by `s` and activations by `t` over `Int` satisfies exact product scaling `(w * s) * (t * x) = (s * t) * (w * x)` (in particular invariant when `s * t = 1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fixed-Point Group-Wise Quantization Smoothing Exact Bilinear-Rescaling Identity) (Python `0/0/0`, `d3484f65baa3a433`):** exact-Q/integer verification.
