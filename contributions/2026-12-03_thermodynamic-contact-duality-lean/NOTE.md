# Geometric Duality & Incremental Variational Principles for Thermodynamic Transport: Constructive Lean 4 Universal Fenchel-Young Transport Duality, Universal Euler Homogeneous Gibbs-Duhem & Zero-Axiom [] Onsager Kernel

- **Original Paper:** Mostafa Rostampour, [arXiv:2612.03710](https://arxiv.org/abs/2612.03710)
- **Date (UTC):** 2026-12-03T12:59:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`efaa7585ce56b29f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_thermodynamic_contact_duality.py`](src/verify_thermodynamic_contact_duality.py), [`lean/ThermodynamicContactDuality.lean`](lean/ThermodynamicContactDuality.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mostafa Rostampour ([arXiv:2612.03710](https://arxiv.org/abs/2612.03710), *Geometric Duality and Incremental Variational Principles for Thermodynamic Transport*) develops contact-geometric Legendre duality and variational principles for irreversible thermodynamic transport.

## Our Verified Contribution

1. **Universal Quadratic Fenchel-Young Dissipation Duality `R*Phi(x) + R*Phi*(p) - 2*R*x*p = (R*x - p)^2 >= 0`, Universal Euler Degree-1 Homogeneous Potential Gibbs-Duhem Identity & Zero-Axiom `[]` Onsager Transport Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively dissipation nonnegativity and Legendre contact duality.
2. **Onsager Dissipation Potential, Legendre Dual & Gibbs-Duhem Contact Audit (Python `0/0/0`):** certifies exact rational transport duality.
