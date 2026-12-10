# Sweep #28849 — Wavenumber-explicit stability and convergence analysis of spherical perfectly matched layer problems for wave scattering (`arXiv:2612.08540`, Cycle #3278)

- **Date:** 2026-12-10
- **Paper:** *Wavenumber-explicit stability and convergence analysis of spherical perfectly matched layer problems for wave scattering*, `arXiv:2612.08540` (`Numerical Analysis (math.NA)`)
- **Contribution:** [#25863 — `contributions/2026-12-10_spherical_pml_wave_stability/NOTE.md`](../contributions/2026-12-10_spherical_pml_wave_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28754` | **Verifier SHA-256:** `f6e9a6cee8ee7954b038feb3cc98c202c6f4adabd2695b7da350c6e6dca7c350`
- **Verification:** **CLEAN PASS** — `python -W error verify_spherical_pml_wave_stability.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SphericalPmlWaveStability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Helmholtz/Maxwell PML suites confirming cubic-stretch fundamental integral S(3)=4, complex coordinate stretch coercivity, and kappa^{-1} inf-sup scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including complex_stretch_real_part_ge_one, simpson_pml_integral_exact, and helmholtz_flux_norm_nonneg (ALL_ZERO_BAD)
