# Constraining the Geometry of Little Red Dots from their Scattering-Broadened Emission Lines (`arXiv:2612.09829`)

- **Cycle:** `#2825` | **Contrib:** `#23215` | **Sweep:** `#25726`
- **Opportunity ID:** `OPP-2026-12-10-25631`
- **Domain:** `Astrophysics & Active Galactic Nuclei, Little Red Dots Thomson Scattering (astro-ph.GA, astro-ph.HE)`
- **Python Verifier (`-W error`):** [`verify_lrd_thomson_scattering.py`](./verify_lrd_thomson_scattering.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8a4f038842ed76ece947257495e4986d7e39e5fb3f4a6b0ec7704eef4af67b2a`
- **Lean 4.36.0 Module:** [`LrdThomsonScattering.lean`](./LrdThomsonScattering.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies backlit exponential line widths w=(190+330*tau)*s (520..1180 km/s), column brackets 3/2 <= N_e/1e24 <= 9/2, reflection dominance, and symmetric-wing ratio 20/3.

- Verified 3 exact-Q suites covering backlit shell width scaling, reflection vs intrinsic FWHM brackets, symmetric-wing ratio, and spherical diffusion Jacobian 1/(3*tau^2)
- Formalized 20 Init-only Lean 4.36.0 theorems including backlit_width_difference, refl_exceeds_backlit, wing_symmetry_cross_monotone, and diffusion_flux_step_identity (ALL_ZERO_BAD)
