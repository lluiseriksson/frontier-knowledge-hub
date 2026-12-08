# Sweep #19925 — On the location of the maximum horizontal velocity in irrotational capillary-gravity waves (`arXiv:2612.11082`, Cycle #1918)

- **Date:** 2026-12-08
- **Paper:** *On the location of the maximum horizontal velocity in irrotational capillary-gravity waves*, `arXiv:2612.11082` (`Fluid Mechanics & Free Boundary PDEs (math.AP)`)
- **Contribution:** [#18429 — `contributions/2026-12-08_capillary_gravity_max_velocity/NOTE.md`](../contributions/2026-12-08_capillary_gravity_max_velocity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19955` | **Verifier SHA-256:** `96091252589cbd07a74931bc791b99388a664a4dc7f1aa4ddbcfbcac23956982`
- **Verification:** **CLEAN PASS** — `python -W error verify_capillary_gravity_max_velocity.py` -> `CHECKS=161`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CapillaryGravityMaxVelocity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 161 exact-Q identities: rational hyperbolic dispersion sinh^2(n d_*) = (3^n-1)^2/(4*3^n) and mu_n = n(3^n+1)/(3^n-1) at d_* = (1/2) ln 3, lambda_* = 6 sigma, and monotone r^2 = (8+6d)/(20+9d)
- Formalized 20 Init-only Lean 4.36.0 theorems proving hyp_pythagorean_exact, exact modes n=1,2, and cross-multiplied r^2 monotonicity (ALL_ZERO_BAD)
