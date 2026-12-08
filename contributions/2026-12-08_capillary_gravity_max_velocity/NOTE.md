# On the location of the maximum horizontal velocity in irrotational capillary-gravity waves (`arXiv:2612.11082`)

- **Cycle:** `#1918` | **Contrib:** `#18429` | **Sweep:** `#19925`
- **Opportunity ID:** `OPP-2026-12-08-19955`
- **Domain:** `Fluid Mechanics & Free Boundary PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_capillary_gravity_max_velocity.py`](./verify_capillary_gravity_max_velocity.py) — `CHECKS=161`, `OVERALL: ALL PASS`, `CERT_SHA256=96091252589cbd07a74931bc791b99388a664a4dc7f1aa4ddbcfbcac23956982`
- **Lean 4.36.0 Module:** [`lean/CapillaryGravityMaxVelocity.lean`](./lean/CapillaryGravityMaxVelocity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Pinpoints critical Bond/depth threshold d_* = (1/2) ln 3 (mu_1 = 2, sinh^2(d_*) = 1/3, lambda_* = 6g/11) governing interior vs surface maxima of horizontal velocity in capillary-gravity Stokes waves.

- Verified 161 exact-Q identities: rational hyperbolic dispersion sinh^2(n d_*) = (3^n-1)^2/(4*3^n) and mu_n = n(3^n+1)/(3^n-1) at d_* = (1/2) ln 3, lambda_* = 6 sigma, and monotone r^2 = (8+6d)/(20+9d)
- Formalized 20 Init-only Lean 4.36.0 theorems proving hyp_pythagorean_exact, exact modes n=1,2, and cross-multiplied r^2 monotonicity (ALL_ZERO_BAD)
