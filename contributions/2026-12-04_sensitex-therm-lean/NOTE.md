# SensiTeX: Sensitivity-Guided Recovery of Temperature, Emissivity, and Texture from Thermal Hyperspectral Images: Constructive Lean 4 Universal Kirchhoff Radiance Convexity proving that for an opaque surface with scaled emissivity `eps` and reflectivity `rho` (`eps + rho = S`), observed radiance `eps * bObj + rho * bEnv` lies strictly between environmental `bEnv` and blackbody `bObj` radiance (`bEnv <= bObj -> S * bEnv <= eps * bObj + rho * bEnv <= S * bObj`)

- **Original Paper:** Jiale Lin, Jiashuo Chen, Bingxuan Song, Xin Yuan, Fanglin Bao, [arXiv:2612.05254](https://arxiv.org/abs/2612.05254)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`17b952c6a4287927`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sensitex_therm.py`](src/verify_sensitex_therm.py), [`lean/SensitexTherm.lean`](lean/SensitexTherm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiale Lin, Jiashuo Chen, Bingxuan Song, Xin Yuan, Fanglin Bao ([arXiv:2612.05254](https://arxiv.org/abs/2612.05254), *SensiTeX: Sensitivity-Guided Recovery of Temperature, Emissivity, and Texture from Thermal Hyperspectral Images*) study SensiTeX: Sensitivity-Guided Recovery of Temperature, Emissivity, and Texture from Thermal Hyperspectral Images.

## Our Verified Contribution

1. **Universal Kirchhoff Radiance Convexity proving that for an opaque surface with scaled emissivity `eps` and reflectivity `rho` (`eps + rho = S`), observed radiance `eps * bObj + rho * bEnv` lies strictly between environmental `bEnv` and blackbody `bObj` radiance (`bEnv <= bObj -> S * bEnv <= eps * bObj + rho * bEnv <= S * bObj`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SensiTeX Thermal Hyperspectral Opaque Kirchhoff Emissivity-Reflectivity Law) (Python `0/0/0`, `17b952c6a4287927`):** exact-Q/integer verification.
