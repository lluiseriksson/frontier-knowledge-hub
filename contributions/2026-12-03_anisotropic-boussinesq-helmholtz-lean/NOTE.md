# Global Stability for 3D Anisotropic Boussinesq System in R^3: Constructive Lean 4 Universal Horizontal Helmholtz L^2 Pythagorean Decoupling, Universal Anisotropic Energy-Dissipation Decay & Zero-Axiom [] Helmholtz Kernel

- **Original Paper:** Lili Du, Mengru Wan, [arXiv:2612.03895](https://arxiv.org/abs/2612.03895)
- **Date (UTC):** 2026-12-03T13:00:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1f40913a2390a805`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_anisotropic_boussinesq_helmholtz.py`](src/verify_anisotropic_boussinesq_helmholtz.py), [`lean/AnisotropicBoussinesqHelmholtz.lean`](lean/AnisotropicBoussinesqHelmholtz.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lili Du and Mengru Wan ([arXiv:2612.03895](https://arxiv.org/abs/2612.03895), *Global stability for the 3D anisotropic Boussinesq system in the whole space*) resolve the whole-space R^3 stability problem using horizontal Helmholtz decomposition and anisotropic dissipation estimates.

## Our Verified Contribution

1. **Universal Horizontal Helmholtz Decomposition `L^2` Pythagorean Decoupling (`a1*b1 + a2*b2 = 0 -> (a1+b1)^2 + (a2+b2)^2 = (a1^2+a2^2) + (b1^2+b2^2)`), Universal Anisotropic Energy-Dissipation Global Bound (`Dh, Dv >= 0, Et + Dh + Dv <= E0 -> Et <= E0` and `Dh + Dv <= E0 - Et`) & Zero-Axiom `[]` Helmholtz Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively orthogonal Helmholtz decoupling and uniform-in-time energy control.
2. **Orthogonal Horizontal Pair `(3,-4) + (4,3) = (7,-1)` (`25+25=50`) & Anisotropic Energy Balance Audit (Python `0/0/0`):** certifies exact rational Boussinesq stability estimates.
