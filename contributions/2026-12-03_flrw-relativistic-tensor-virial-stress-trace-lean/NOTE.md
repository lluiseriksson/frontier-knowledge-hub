# Relativistic Tensor Virial Theorem in FLRW Spacetimes: Constructive Lean 4 Universal Perfect-Fluid Stress-Trace/Active-Mass Laws, Virial Boundary Bound & Zero-Axiom [] Dispersion Kernel

- **Original Paper:** P. P. Avelino & S. R. Pinto, [arXiv:2612.04127](https://arxiv.org/abs/2612.04127)
- **Date (UTC):** 2026-12-03T09:22:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`046f31df871d8ee5`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_flrw_relativistic_tensor_virial.py`](src/verify_flrw_relativistic_tensor_virial.py), [`lean/FLRWRelativisticTensorVirial.lean`](lean/FLRWRelativisticTensorVirial.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

P. P. Avelino and S. R. Pinto ([arXiv:2612.04127](https://arxiv.org/abs/2612.04127), *Relativistic Tensor Virial Theorem in FLRW Spacetimes*) derive a relativistic tensor virial identity in spatially flat FLRW spacetimes showing that time-averaged integrated spatial stresses vanish for confined bounded-energy systems.

## Our Verified Contribution

1. **Universal FLRW Perfect-Fluid Stress-Trace & Active-Mass Laws, Universal Virial Boundary Bound `|I(T) - I(0)| <= 2M` & Zero-Axiom `[]` Relativistic Dispersion Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact stress-trace (`T=0` radiation, `-rho` dust, `-4rho` vacuum) and Friedmann active-mass identities, proves the universal bounded-virial decay envelope, and certifies Pythagorean 4-momentum dispersion `E^2 - p^2 = m^2` with zero axioms.
2. **Exact Perfect-Fluid Trace, Spatial Stress-Trace `p^2/E = E - m^2/E` & FLRW Scaling Exponents Audit (Python `0/0/0`):** verifies exact rational dispersion, boundary decay over `21x21` pairs, and continuity scaling `-3(1+w)`.
