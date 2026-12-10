# Virgo IV: A Diffuse Dwarf Galaxy Hidden in the Sagittarius Stream (`arXiv:2612.15439`)

- **Cycle:** `#3404` | **Contrib:** `#26774` | **Sweep:** `#29865`
- **Opportunity ID:** `OPP-2026-12-10-29770`
- **Domain:** `Astrophysics of Galaxies (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_virgo_iv_dwarf_sgr_stream.py`](./verify_virgo_iv_dwarf_sgr_stream.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=07c3ca50bea5520c951bdce343f419f4c3ea8c04b38c1d002cb2b65fefe39291`
- **Lean 4.36.0 Module:** [`VirgoIvDwarfSgrStream.lean`](./VirgoIvDwarfSgrStream.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Plummer profile P(R) = (1 + R^2/r_h^2)^(-2) & Bayesian membership posterior 0 < p_{mem,i} < 1 monotonicity, Virgo IV 97 km/s counter-rotation above Sagittarius stream (v_sys = 162.2 km/s, sigma_v = 3.7 km/s, M/L ~ 10^3), and Jacobi tidal cube scaling r_J^3.

- Verified 3 exact-Q Virgo IV dwarf-galaxy suites confirming Plummer radial decay, 0 < p_mem < 1 posterior bounds, 97 km/s Sgr stream separation, and Jacobi r_J^3 scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including plummer_fraction_strict_inc, wolf_mass_scaling_monotone, and jacobi_denominator_pos (ALL_ZERO_BAD)
