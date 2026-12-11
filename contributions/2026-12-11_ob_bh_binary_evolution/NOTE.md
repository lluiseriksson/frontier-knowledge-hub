# Circular orbits despite strong kicks: tidal and mass-transfer evolution of OB-star--black-hole binaries (`arXiv:2612.17156`)

- **Cycle:** `#3580` | **Contrib:** `#27695` | **Sweep:** `#30931`
- **Opportunity ID:** `OPP-2026-12-11-30391`
- **Domain:** `Solar and Stellar Astrophysics (astro-ph.SR); Astrophysics of Galaxies (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_ob_bh_binary_evolution.py`](./verify_ob_bh_binary_evolution.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0e2ca43ece8ae5d3470c63c41623922077a16fc0adb464ed73e07e6448bc6863`
- **Lean 4.36.0 Module:** [`ObBhBinaryEvolution.lean`](./ObBhBinaryEvolution.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies OB+BH binary population-synthesis selection & orbital evolution across 5 MW/LMC systems (eq:selection, eq:radial-velocity, eq:combined-likelihood-complete): mass-function identity q^3/(1+q)^2, f_MT = 3/5 non-conservative transfer, and N_pred,30Dor <= 5 cut.

- Verified 3 exact-Q binary-astrophysics suites confirming q > 1/3 mass-ratio cuts, non-conservative mass retention 3/5, and fallback kick bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including observed_ob_bh_system_count, mass_ratio_above_one_third, and mass_transfer_retention_plus_loss (ALL_ZERO_BAD)
