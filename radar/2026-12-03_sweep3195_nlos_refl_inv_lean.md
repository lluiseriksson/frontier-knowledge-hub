# Sweep #3195 — Physically Based Neural Inverse Rendering for Reflectance-Aware Non-Line-of-Sight Reconstruction: Constructive Lean 4 Universal BRDF energy-conservation bound proving under `aDiff + aSpec <= eMax`, specular reflectance strictly augments isotropic diffuse intensity (`aDiff < aDiff + aSpec`) whenever `1 <= aSpec` while respecting passive reflectance cap `eMax` (`arXiv:2612.03146`)

- **Date (UTC):** 2026-12-04T04:51:20Z
- **Original author(s):** Ziheng Wang, Qilin Sun ([arXiv:2612.03146](https://arxiv.org/abs/2612.03146))
- **Contribution:** `contributions/2026-12-03_nlos-refl-inv-lean` (#3104)
- **Verification:** Python `0/0/0` (`e1f849f1b2faed5a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal BRDF energy-conservation bound proving under `aDiff + aSpec <= eMax`, specular reflectance strictly augments isotropic diffuse intensity (`aDiff < aDiff + aSpec`) whenever `1 <= aSpec` while respecting passive reflectance cap `eMax` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Reflectance-Aware NLOS Diffuse-Specular Energy Conservation Bound) (`0/0/0`):** exact arithmetic audit (`e1f849f1b2faed5a`).
