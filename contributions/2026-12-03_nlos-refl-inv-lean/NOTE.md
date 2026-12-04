# Physically Based Neural Inverse Rendering for Reflectance-Aware Non-Line-of-Sight Reconstruction: Constructive Lean 4 Universal BRDF energy-conservation bound proving under `aDiff + aSpec <= eMax`, specular reflectance strictly augments isotropic diffuse intensity (`aDiff < aDiff + aSpec`) whenever `1 <= aSpec` while respecting passive reflectance cap `eMax`

- **Original Paper:** Ziheng Wang, Qilin Sun, [arXiv:2612.03146](https://arxiv.org/abs/2612.03146)
- **Date (UTC):** 2026-12-04T04:51:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e1f849f1b2faed5a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nlos_refl_inv.py`](src/verify_nlos_refl_inv.py), [`lean/NlosReflInv.lean`](lean/NlosReflInv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ziheng Wang, Qilin Sun ([arXiv:2612.03146](https://arxiv.org/abs/2612.03146), *Physically Based Neural Inverse Rendering for Reflectance-Aware Non-Line-of-Sight Reconstruction*) study Physically Based Neural Inverse Rendering for Reflectance-Aware Non-Line-of-Sight Reconstruction.

## Our Verified Contribution

1. **Universal BRDF energy-conservation bound proving under `aDiff + aSpec <= eMax`, specular reflectance strictly augments isotropic diffuse intensity (`aDiff < aDiff + aSpec`) whenever `1 <= aSpec` while respecting passive reflectance cap `eMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Reflectance-Aware NLOS Diffuse-Specular Energy Conservation Bound) (Python `0/0/0`, `e1f849f1b2faed5a`):** exact-Q/integer verification.
