# Placing the Bottleneck: Spatial Latent Scene Representations for World Models (`arXiv:2612.11483`)

- **Cycle:** `#2122` | **Contrib:** `#18788` | **Sweep:** `#20574`
- **Opportunity ID:** `OPP-2026-12-08-20604`
- **Domain:** `Spatial World Models & Closest-Point Ray Geometry (cs.CV, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_spatial_latent_ray_termination_gap.py`](./verify_spatial_latent_ray_termination_gap.py) — `CHECKS=5`, `OVERALL: ALL PASS`, `CERT_SHA256=4b7ccdbc73543e4b756a73e8d63222f2135721b046ce996cd2b7e94107587830`
- **Lean 4.36.0 Module:** [`lean/SpatialLatentRayTerminationGap.lean`](./lean/SpatialLatentRayTerminationGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies clamped ray-intersection depth tau* >= 0 orthogonality and nonnegative relative squared distance gaps d^2 - min d^2 >= 0.

- Verified 5 exact-Q Q^3 ray projection orthogonality checks and relative latent ellipsoid distance margins
- Formalized 20 Init-only Lean 4.36.0 theorems including clampZero_mono, safeDen_pos, and relSqGap_nonneg (ALL_ZERO_BAD)
