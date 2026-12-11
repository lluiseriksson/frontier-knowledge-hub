# Self-similar solutions and asymptotic behaviour for anisotropic diffusion in the mixed regime (`arXiv:2612.17226`)

- **Cycle:** `#3548` | **Contrib:** `#27663` | **Sweep:** `#30899`
- **Opportunity ID:** `OPP-2026-12-11-30359`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_anisotropic_mixed_diffusion_ssfs.py`](./verify_anisotropic_mixed_diffusion_ssfs.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8fda8b9949be482cf62bf00432e3c7889eb3116a58a6ad17fa8b99045effbaab`
- **Lean 4.36.0 Module:** [`AnisotropicMixedDiffusionSsfs.lean`](./AnisotropicMixedDiffusionSsfs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies mixed-regime anisotropic porous-medium self-similar exponents (H1, H2, H3, alfa, ai): L^1 mass conservation sum_{i=1}^N sigma_i = 1 guaranteeing sum a_i = alpha, critical mass positivity N*(m_bar - 1) + 2 > 0, and H3 positivity sigma_i > 0.

- Verified 3 exact-Q mixed-diffusion PDE suites confirming L^1 mass conservation across 3D fast/linear/slow exponents (2/3, 1, 4/3) & asymmetric triples
- Formalized 20 Init-only Lean 4.36.0 theorems including sigma_sum_conservation_three, h2_critical_mass_denom_pos, and h3_implies_sigma_pos (ALL_ZERO_BAD)
