# SteerSlider: Continuous Appearance Editing of 3D Assets: Constructive Lean 4 Universal semantic-slider trajectory additivity (`z(t1 + t2) = z(t1) + t2 * v`) and quadratic displacement proportionality `(z(t2) - z(t1))^2 = (t2 - t1)^2 * v^2`

- **Original Paper:** Yiping Han, Andrea Rigo, Tao Wu, Serkan Sulun, Muhammad Atif Butt, Luca Stornaiuolo, [arXiv:2612.01602](https://arxiv.org/abs/2612.01602)
- **Date (UTC):** 2026-12-04T02:34:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6123837c1c69dd71`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_steerslider_3d_path.py`](src/verify_steerslider_3d_path.py), [`lean/Steerslider3dPath.lean`](lean/Steerslider3dPath.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yiping Han, Andrea Rigo, Tao Wu, Serkan Sulun, Muhammad Atif Butt, Luca Stornaiuolo ([arXiv:2612.01602](https://arxiv.org/abs/2612.01602), *SteerSlider: Continuous Appearance Editing of 3D Assets*) study SteerSlider: Continuous Appearance Editing of 3D Assets.

## Our Verified Contribution

1. **Universal semantic-slider trajectory additivity (`z(t1 + t2) = z(t1) + t2 * v`) and quadratic displacement proportionality `(z(t2) - z(t1))^2 = (t2 - t1)^2 * v^2` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SteerSlider Continuous 3D Appearance Path Additivity and Step Scaling) (Python `0/0/0`, `6123837c1c69dd71`):** exact-Q/integer verification.
