# General conditions for traveling wave formation and morphology in cell populations with chemotaxis toward consumable resources (`arXiv:2612.08799`)

- **Cycle:** `#3198` | **Contrib:** `#25453` | **Sweep:** `#28324`
- **Opportunity ID:** `OPP-2026-12-10-28229`
- **Domain:** `Analysis of PDEs / Populations and Evolution (math.AP; q-bio.PE)`
- **Python Verifier (`-W error`):** [`verify_chemotaxis_traveling_waves.py`](./verify_chemotaxis_traveling_waves.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=365d025a68bea63ac24bff2c9786d31a3650b06a763cba26eab20303fa4ab9bb`
- **Lean 4.36.0 Module:** [`ChemotaxisTravelingWaves.lean`](./ChemotaxisTravelingWaves.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies moving-frame mass-conservation limit (B_-, N_-) = (delta*N_+, 0) lem:positivity_N, discrete flux-telescoping conservation eq:1d-twp, and degenerate diffusion transform U = D_B(N)*B eq:transformation.

- Verified 3 exact-Q PDE traveling-wave suites confirming asymptotic biomass-resource conservation, exact discrete flux telescoping, and positive transform U = 9/5
- Formalized 20 Init-only Lean 4.36.0 theorems including mass_balance_asymptotic_invariant, flux_telescoping_vanishes, and degenerate_diffusion_transform_pos (ALL_ZERO_BAD)
