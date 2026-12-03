# Local Minimizers of the Nematic Surfaces Energy Functional: Constructive Lean 4 Universal Coaxial-Ring Goldschmidt Threshold h/R = 1/2, Oseen-Frank Splay-Twist-Bend Energy Positivity & Zero-Axiom [] Catenoid Bracket Kernel

- **Original Paper:** Giulia Bevilacqua, Chiara Lonati, Luca Lussardi, Alfredo Marzocchi, [arXiv:2612.04134](https://arxiv.org/abs/2612.04134)
- **Date (UTC):** 2026-12-03T11:43:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`73a67e00273c3225`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nematic_surface_goldschmidt_energy.py`](src/verify_nematic_surface_goldschmidt_energy.py), [`lean/NematicSurfaceGoldschmidtEnergy.lean`](lean/NematicSurfaceGoldschmidtEnergy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Giulia Bevilacqua, Chiara Lonati, Luca Lussardi, and Alfredo Marzocchi ([arXiv:2612.04134](https://arxiv.org/abs/2612.04134), *On the local minimizers of the nematic surfaces energy functional*) analyze stability and local minimizers of nematic liquid-crystal films spanning two coaxial rings.

## Our Verified Contribution

1. **Universal Coaxial-Ring Cylinder-vs-Goldschmidt-Disks Area Factorization `4*R*h - 2*R^2 = 2*R*(2*h - R)` (Exact Phase Transition `h/R = 1/2`), Universal Oseen-Frank Elastic Energy Nonnegativity `K1 s^2 + K2 t^2 + K3 b^2 >= 0` & Zero-Axiom `[]` Catenoid Taylor Ratio Bracket `1/2 < 750/1129 < 2/3` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the coaxial-ring area threshold and elastic energy lower bound.
2. **Goldschmidt Area Transition, Oseen-Frank Uniform-vs-Distorted Energy (`49/120`) & Catenoid Waist Ratio Audit (Python `0/0/0`):** certifies exact rational variational bounds.
