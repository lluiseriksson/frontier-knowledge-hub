# Conditional Thermal Radiative Transfer Scheme: Constructive Lean 4 Universal Discrete Radiation-Material Total Energy Conservation, Universal Eddington-Factor Realizability [0,1] & Diffusion Limit f_E=1/3 & Zero-Axiom [] TRT Kernel

- **Original Paper:** Andrés Galindo-Olarte, Joshua Burby, Irene M. Gamba, Ben S. Southworth, William Taitano, [arXiv:2612.04267](https://arxiv.org/abs/2612.04267)
- **Date (UTC):** 2026-12-03T12:59:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`42e965d2bf0933be`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_conditional_radiative_transfer.py`](src/verify_conditional_radiative_transfer.py), [`lean/ConditionalRadiativeTransfer.lean`](lean/ConditionalRadiativeTransfer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrés Galindo-Olarte, Joshua Burby, Irene M. Gamba, Ben S. Southworth, and William Taitano ([arXiv:2612.04267](https://arxiv.org/abs/2612.04267), *A novel conditional formulation of thermal radiative transfer: a conservative and asymptotic-preserving scheme*) construct a discrete energy-conserving, diffusion-asymptotic-preserving radiative transfer scheme closed via the conditional Eddington factor.

## Our Verified Contribution

1. **Universal 2-Cell Staggered Discrete Radiation-Material Total Energy Conservation under Arbitrary Flux `F` & Stiff Exchanges `Q1, Q2`, Universal Eddington-Factor Realizability `0 <= f_E <= 1` & Exact Isotropic Diffusion Limit `f_E = 1/3` (`Ia = 2*Ic`) & Zero-Axiom `[]` TRT Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively discrete conservation and asymptotic-preserving moment realizability.
2. **2-Cell Staggered Total-Energy Conservation (`18 == 18`) & Isotropic (`1/3`) / Free-Streaming (`1`) / Transverse (`0`) Eddington Audit (Python `0/0/0`):** certifies exact rational moment bounds.
