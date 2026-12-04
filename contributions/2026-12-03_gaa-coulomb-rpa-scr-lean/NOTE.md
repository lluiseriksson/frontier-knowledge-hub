# Large-Scale Acceleration of Structure-Aware Coulomb Kernels and Lindhard Screening for Gate-All-Around Transistors: Constructive Lean 4 Universal RPA dielectric-screening attenuation proving that whenever dielectric screening satisfies `1 <= eps` and `v_scr * eps = v_bare`, the screened nanowire Coulomb matrix element never exceeds the bare Coulomb kernel (`v_scr <= v_bare`)

- **Original Paper:** Krishnendu Ghosh, Borna Obradovic, [arXiv:2612.02726](https://arxiv.org/abs/2612.02726)
- **Date (UTC):** 2026-12-04T02:34:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0c6efad659b32b4c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaa_coulomb_rpa_scr.py`](src/verify_gaa_coulomb_rpa_scr.py), [`lean/GaaCoulombRpaScr.lean`](lean/GaaCoulombRpaScr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Krishnendu Ghosh, Borna Obradovic ([arXiv:2612.02726](https://arxiv.org/abs/2612.02726), *Large-Scale Acceleration of Structure-Aware Coulomb Kernels and Lindhard Screening for Gate-All-Around Transistors*) study Large-Scale Acceleration of Structure-Aware Coulomb Kernels and Lindhard Screening for Gate-All-Around Transistors.

## Our Verified Contribution

1. **Universal RPA dielectric-screening attenuation proving that whenever dielectric screening satisfies `1 <= eps` and `v_scr * eps = v_bare`, the screened nanowire Coulomb matrix element never exceeds the bare Coulomb kernel (`v_scr <= v_bare`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gate-All-Around Transistor RPA Lindhard Dielectric Screening Attenuation Bound) (Python `0/0/0`, `0c6efad659b32b4c`):** exact-Q/integer verification.
