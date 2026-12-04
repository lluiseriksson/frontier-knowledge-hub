# Sweep #5249 — SensiTeX: Sensitivity-Guided Recovery of Temperature, Emissivity, and Texture from Thermal Hyperspectral Images: Constructive Lean 4 Universal Kirchhoff Radiance Convexity proving that for an opaque surface with scaled emissivity `eps` and reflectivity `rho` (`eps + rho = S`), observed radiance `eps * bObj + rho * bEnv` lies strictly between environmental `bEnv` and blackbody `bObj` radiance (`bEnv <= bObj -> S * bEnv <= eps * bObj + rho * bEnv <= S * bObj`) (`arXiv:2612.05254`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Jiale Lin, Jiashuo Chen, Bingxuan Song, Xin Yuan, Fanglin Bao ([arXiv:2612.05254](https://arxiv.org/abs/2612.05254))
- **Contribution:** `contributions/2026-12-04_sensitex-therm-lean` (#5085)
- **Verification:** Python `0/0/0` (`17b952c6a4287927`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Kirchhoff Radiance Convexity proving that for an opaque surface with scaled emissivity `eps` and reflectivity `rho` (`eps + rho = S`), observed radiance `eps * bObj + rho * bEnv` lies strictly between environmental `bEnv` and blackbody `bObj` radiance (`bEnv <= bObj -> S * bEnv <= eps * bObj + rho * bEnv <= S * bObj`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SensiTeX Thermal Hyperspectral Opaque Kirchhoff Emissivity-Reflectivity Law) (`0/0/0`):** exact arithmetic audit (`17b952c6a4287927`).
