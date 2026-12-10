# Sweep #25726 — Constraining the Geometry of Little Red Dots from their Scattering-Broadened Emission Lines (`arXiv:2612.09829`, Cycle #2825)

- **Date:** 2026-12-10
- **Paper:** *Constraining the Geometry of Little Red Dots from their Scattering-Broadened Emission Lines*, `arXiv:2612.09829` (`Astrophysics & Active Galactic Nuclei, Little Red Dots Thomson Scattering (astro-ph.GA, astro-ph.HE)`)
- **Contribution:** [#23215 — `contributions/2026-12-10_lrd_thomson_scattering_geometries/NOTE.md`](../contributions/2026-12-10_lrd_thomson_scattering_geometries/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25631` | **Verifier SHA-256:** `8a4f038842ed76ece947257495e4986d7e39e5fb3f4a6b0ec7704eef4af67b2a`
- **Verification:** **CLEAN PASS** — `python -W error verify_lrd_thomson_scattering.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LrdThomsonScattering.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering backlit shell width scaling, reflection vs intrinsic FWHM brackets, symmetric-wing ratio, and spherical diffusion Jacobian 1/(3*tau^2)
- Formalized 20 Init-only Lean 4.36.0 theorems including backlit_width_difference, refl_exceeds_backlit, wing_symmetry_cross_monotone, and diffusion_flux_step_identity (ALL_ZERO_BAD)
