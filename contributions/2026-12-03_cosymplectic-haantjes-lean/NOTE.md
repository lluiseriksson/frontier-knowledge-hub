# Cosymplectic--Haantjes Manifolds & Integrable Hamiltonian Mechanics: Constructive Lean 4 Universal 2-DOF Canonical Poisson Bracket Antisymmetry ({F, G} = -{G, F}) & Self-Involution ({F, F} = 0) + Zero-Axiom [] Oscillator Kernel

- **Original Paper:** R. Azuaje, P. Tempesta, [arXiv:2612.03859](https://arxiv.org/abs/2612.03859)
- **Date (UTC):** 2026-12-03T15:43:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9a8c1051153dc058`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_cosymplectic_haantjes.py`](src/verify_cosymplectic_haantjes.py), [`lean/CosymplecticHaantjes.lean`](lean/CosymplecticHaantjes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

R. Azuaje and P. Tempesta ([arXiv:2612.03859](https://arxiv.org/abs/2612.03859), *Cosymplectic-Haantjes manifolds and Hamiltonian mechanics*) introduce cosymplectic--Haantjes manifolds for time-dependent integrable Hamiltonian systems, generating families of first integrals in involution and Hamilton--Jacobi separation variables.

## Our Verified Contribution

1. **Universal 2-DOF Canonical Poisson Bracket Antisymmetry (`{F, G} = -{G, F}`) & Self-Involution (`{F, F} = 0`) + Zero-Axiom `[]` 2-DOF Oscillator Involution Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact canonical involution algebra.
2. **Exact-Q 4D Phase-Space Harmonic Oscillator Involution Audit (`4/4 = 0`, Python `0/0/0`):** checks `{I1, I2} = {I2, I1} = {I1, I1} = {I2, I2} = 0`.
