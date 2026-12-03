# Integrable Repulsive 1D NLS Hydrodynamic Diffusive Correlations: Constructive Lean 4 Scattering Kernel Peak, GHD Onsager Diffusion PSD/Charge Conservation & Euler-Diffusive Separation

- **Original Paper:** Maciej Lebek, Milosz Panfil & Alvise Bastianello, [arXiv:2612.02278](https://arxiv.org/abs/2612.02278)
- **Date (UTC):** 2026-12-03T03:40:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f07d5261a160f523`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_nls_ghd_diffusive_correlations.py`](src/verify_nls_ghd_diffusive_correlations.py), [`lean/NlsGhdDiffusiveCorrelations.lean`](lean/NlsGhdDiffusiveCorrelations.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maciej Lebek, Milosz Panfil, and Alvise Bastianello ([arXiv:2612.02278](https://arxiv.org/abs/2612.02278), *Hydrodynamic diffusive correlations in the integrable Non-Linear Schrodinger equation*) derive and validate subleading diffusive-scale correlation functions in the repulsive classical 1D NLS equation via Generalized Hydrodynamics (GHD) and soliton gases, beyond leading ballistic Euler-scale propagation.

## Our Verified Contribution

1. **Repulsive 1D NLS Scattering Kernel Peak, GHD Onsager Diffusion PSD & Ballistic Limit (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively: (a) repulsive 1D NLS two-body scattering kernel `phi(Delta) = 2c/(Delta^2 + c^2)` (`c > 0`) is even, strictly positive, and satisfies `c * phi(Delta) <= 2` with equality **iff `Delta = 0`**; (b) for ANY discrete rapidity grid with nonnegative GHD scattering weights `w_{ij} >= 0`, the Onsager diffusion quadratic form `Q(u) = sum w_{ij}(u_i - u_j)^2` is unconditionally nonnegative (entropy production `>= 0`) and vanishes identically on constant modes (exact total charge conservation `D * 1 = 0`); (c) exact vanishing `Q(u) = 0` in the free/equal-velocity ballistic limit (`w_{ij} = 0`); and (d) Euler-vs-diffusive macroscopic scale separation `1 < t < t^2` (`1 < sqrt(t) < t`) for all `t >= 2`.
2. **Exact GHD Onsager Matrix & Scattering Kernel Audit (Python `0/0/0`):** Audits `20` scattering-kernel peak checks and explicit `5 x 5` exact-rational Onsager matrices across `3` couplings `c in {1/2, 1, 3}`, confirming symmetry `D^T = D`, zero row/col sums, exact quadratic-form equivalence `u^T D u = sum_{i<j} w_{ij}(u_i - u_j)^2`, and exact ballistic vanishing.
