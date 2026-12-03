# Stability of Measurable Equilibria for Compressible Two-Fluid Systems: Constructive Lean 4 Universal Burgers Cubic Entropy-Dissipation Law, Barotropic Relative-Entropy & Two-Fluid KE Split + Zero-Axiom [] Lax Kernel

- **Original Paper:** Alexis F. Vasseur, Ewelina Zatorska, [arXiv:2612.04248](https://arxiv.org/abs/2612.04248)
- **Date (UTC):** 2026-12-03T11:43:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2cf0b49d3fa9da35`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_two_fluid_rankine_hugoniot_entropy.py`](src/verify_two_fluid_rankine_hugoniot_entropy.py), [`lean/TwoFluidRankineHugoniotEntropy.lean`](lean/TwoFluidRankineHugoniotEntropy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexis F. Vasseur and Ewelina Zatorska ([arXiv:2612.04248](https://arxiv.org/abs/2612.04248), *Stability of measurable equilibria for compressible two-fluid systems*) establish relative-entropy stability for measurable equilibria in compressible two-fluid conservation laws.

## Our Verified Contribution

1. **Universal Burgers Rankine-Hugoniot Cubic Entropy-Dissipation Law `D_eta = -(u_L - u_R)^3 / 12`, Universal Barotropic Relative-Entropy Square & Two-Fluid Kinetic-Energy Split + Zero-Axiom `[]` Lax Shock Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact cubic entropy drop across compressive shocks and exact relative-velocity KE excess.
2. **Rankine-Hugoniot Lax Shock Family, 49-Pair `gamma = 2` Relative-Entropy Square & Two-Fluid Mixture KE Audit (Python `0/0/0`):** verifies exact rational entropy drop and positive mixture kinetic-energy split.
