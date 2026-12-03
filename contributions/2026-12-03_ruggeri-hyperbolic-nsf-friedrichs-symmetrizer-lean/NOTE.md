# Ruggeri's First Hyperbolized Navier-Stokes-Fourier Equations: Constructive Lean 4 Universal Cattaneo-Ruggeri Symmetrizer & Entropy Dissipation, 3x3 Acoustic-Thermal Symmetrizer & Zero-Axiom [] Speeds Kernel

- **Original Paper:** Heinrich Freistuhler, [arXiv:2612.04045](https://arxiv.org/abs/2612.04045)
- **Date (UTC):** 2026-12-03T09:22:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b5e6051184375a97`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ruggeri_hyperbolic_nsf.py`](src/verify_ruggeri_hyperbolic_nsf.py), [`lean/RuggeriHyperbolicNSF.lean`](lean/RuggeriHyperbolicNSF.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Heinrich Freistuhler ([arXiv:2612.04045](https://arxiv.org/abs/2612.04045), *A (Too) Simple Recap of Ruggeri's First Hyperbolized Navier-Stokes-Fourier Equations*) presents a streamlined structural analysis of Ruggeri's symmetric-hyperbolic causal Navier-Stokes-Fourier formulation.

## Our Verified Contribution

1. **Universal Cattaneo-Ruggeri Symmetrization & Nonpositive Entropy Production `-q^2 <= 0`, Universal 3x3 Acoustic-Thermal Friedrichs Symmetrizer & Zero-Axiom `[]` Speeds Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `S*A = (S*A)^T` and `-q^2 <= 0` for Cattaneo heat conduction, proves `S = diag(a^2 b^2, b^2, 1)` symmetrizes the 3x3 acoustic-thermal flux Jacobian for all `(a^2, b^2)`, and certifies exact characteristic speeds `+-3/2` and `c^2 = 13` with zero axioms.
2. **Exact 2x2 Cattaneo, 3x3 Symmetric-Hyperbolic Ruggeri Subsystem & `tau -> 0` Fourier Limit Audit (Python `0/0/0`):** certifies exact Friedrichs symmetry, Lyapunov dissipation `SR = diag(0, -1)`, and divergence of finite wave speed in the parabolic limit.
