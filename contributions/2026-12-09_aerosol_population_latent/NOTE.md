# Generating Particle-Resolved Aerosol Populations from Linear Latent Embeddings and Partial Observations (`arXiv:2612.10370`)

- **Cycle:** `#2601` | **Contrib:** `#21491` | **Sweep:** `#23722`
- **Opportunity ID:** `OPP-2026-12-09-23627`
- **Domain:** `Atmospheric Physics & Machine Learning (physics.ao-ph, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_aerosol_population_latent.py`](./verify_aerosol_population_latent.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d9fe75e7e601acfbdfc3564355acd3172895b5dd4d626b9550e44893cbc8a0f4`
- **Lean 4.36.0 Module:** [`lean/AerosolPopulationLatent.lean`](./lean/AerosolPopulationLatent.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies number/mass distribution bridge P_M(x_i) = (m_i / M_bar) P_N(x_i), moment reciprocals E[m]=M_bar, and two-population linear mixing bounds.

- Verified 3 exact-Q distribution bridge normalization, linear mixing latent envelope (z_N=46/7, z_M=10), and E[m] / E[1/m] reciprocity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mix_lower_bound, mix_upper_bound, and observable_expectation_additive (ALL_ZERO_BAD)
