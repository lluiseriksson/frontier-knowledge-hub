# VITRO: Extracting Objects Sealed in Refractive Containers with Gaussian Ray Tracing (`arXiv:2612.17345`)

- **Cycle:** `#3447` | **Contrib:** `#27202` | **Sweep:** `#30353`
- **Opportunity ID:** `OPP-2026-12-11-30258`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_vitro_refractive_gaussian_ray.py`](./verify_vitro_refractive_gaussian_ray.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9a0622374be149c0e027c372e81775e1fdeb1c1f9e2e3f76e8abf68c9c4d2353`
- **Lean 4.36.0 Module:** [`VitroRefractiveGaussianRay.lean`](./VitroRefractiveGaussianRay.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies alpha-transmittance telescoping conservation T_i alpha_i + T_i(1 - alpha_i) = T_i & medium absorption telescoping, convex Fresnel reflectance/refraction radiance bounds, and Snell/TIR critical-angle inequalities for air-water/glass interfaces.

- Verified 3 exact-Q refractive Gaussian ray-tracing suites confirming transmittance telescoping conservation, Fresnel convex bounds, and air-water Snell/TIR conditions
- Formalized 20 Init-only Lean 4.36.0 theorems including transmittance_telescoping_step, fresnel_radiance_convex_bounds, and snell_water_to_air_tir_critical (ALL_ZERO_BAD)
