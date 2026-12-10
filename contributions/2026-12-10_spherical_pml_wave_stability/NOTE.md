# Wavenumber-explicit stability and convergence analysis of spherical perfectly matched layer problems for wave scattering (`arXiv:2612.08540`)

- **Cycle:** `#3278` | **Contrib:** `#25863` | **Sweep:** `#28849`
- **Opportunity ID:** `OPP-2026-12-10-28754`
- **Domain:** `Numerical Analysis (math.NA)`
- **Python Verifier (`-W error`):** [`verify_spherical_pml_wave_stability.py`](./verify_spherical_pml_wave_stability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f6e9a6cee8ee7954b038feb3cc98c202c6f4adabd2695b7da350c6e6dca7c350`
- **Lean 4.36.0 Module:** [`SphericalPmlWaveStability.lean`](./SphericalPmlWaveStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies power-profile PML damping sigma(r) and exact Simpson-integrated complex stretch S(3) = 4 (eq:power-profile), stretch modulus bounds |alpha|^2 = 13/4 >= 1 & |beta|^2 = 25/9 >= 1 (eq:beta), and wavenumber inf-sup ratio 1/8 with SPD coercivity (cor:inf-sup).

- Verified 3 exact-Q Helmholtz/Maxwell PML suites confirming cubic-stretch fundamental integral S(3)=4, complex coordinate stretch coercivity, and kappa^{-1} inf-sup scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including complex_stretch_real_part_ge_one, simpson_pml_integral_exact, and helmholtz_flux_norm_nonneg (ALL_ZERO_BAD)
