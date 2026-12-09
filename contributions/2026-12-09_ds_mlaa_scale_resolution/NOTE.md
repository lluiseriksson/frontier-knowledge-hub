# DS-MLAA: Resolving Crosstalk and Scale Ambiguity in Joint Activity-Attenuation PET Reconstruction (`arXiv:2612.10156`)

- **Cycle:** `#2671` | **Contrib:** `#21906` | **Sweep:** `#24237`
- **Opportunity ID:** `OPP-2026-12-09-24142`
- **Domain:** `Medical Physics, PET Joint Activity-Attenuation Reconstruction (physics.med-ph)`
- **Python Verifier (`-W error`):** [`verify_ds_mlaa_scale_resolution.py`](./verify_ds_mlaa_scale_resolution.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=30e7dd82c8f46b5c02b139cea112cb5c0eafafabd4228f7d0fe41e48a5c06b3f`
- **Lean 4.36.0 Module:** [`lean/DsMlaaScaleResolution.lean`](./lean/DsMlaaScaleResolution.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dual-scatter PET attenuation ratio kappa != 1 breaking MLAA scale invariance, system determinant -kappa != 0, and exact log recovery.

- Verified 3 exact-Q coupled prompt + dual-scatter ray reconstructions at kappa = 7/5, 6/5, 3/2 with zero forward residuals
- Formalized 20 Init-only Lean 4.36.0 theorems including scale_ambiguity_when_unit_kappa, ds_shift_breaks_scale_ambiguity, and scale_multiplier_uniqueness (ALL_ZERO_BAD)
