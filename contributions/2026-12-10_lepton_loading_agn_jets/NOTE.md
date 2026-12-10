# Lepton Loading and Radio Loudness of Active Galactic Nucleus Jets (`arXiv:2612.09452`)

- **Cycle:** `#2949` | **Contrib:** `#24094` | **Sweep:** `#26740`
- **Opportunity ID:** `OPP-2026-12-10-26645`
- **Domain:** `High Energy Astrophysics (astro-ph.HE)`
- **Python Verifier (`-W error`):** [`verify_lepton_loading_agn.py`](./verify_lepton_loading_agn.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9a4e393094c567bde0b024642db630b47fd2839413f6c1242192e04b79044c5e`
- **Lean 4.36.0 Module:** [`LeptonLoadingAGNJets.lean`](./LeptonLoadingAGNJets.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies jet magnetization parameter scaling sigma propto B^2 / n_pm eq:sigma_parameter, broken power-law particle distribution continuity eq:particle_distribution, synchrotron SED slope steepening, and reconnection flux positivity eq:released energy.

- Verified 3 exact-Q suites covering B^2/n_pm magnetization cross-scaling, p=2,3,4 broken-power-law continuity, and synchrotron break slopes
- Formalized 20 Init-only Lean 4.36.0 theorems including pair_loading_decreases_sigma, sed_steepening_bound, and reconnection_flux_nonneg (ALL_ZERO_BAD)
