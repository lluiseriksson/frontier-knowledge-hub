# Sweep #26740 — Lepton Loading and Radio Loudness of Active Galactic Nucleus Jets (`arXiv:2612.09452`, Cycle #2949)

- **Date:** 2026-12-10
- **Paper:** *Lepton Loading and Radio Loudness of Active Galactic Nucleus Jets*, `arXiv:2612.09452` (`High Energy Astrophysics (astro-ph.HE)`)
- **Contribution:** [#24094 — `contributions/2026-12-10_lepton_loading_agn_jets/NOTE.md`](../contributions/2026-12-10_lepton_loading_agn_jets/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26645` | **Verifier SHA-256:** `9a4e393094c567bde0b024642db630b47fd2839413f6c1242192e04b79044c5e`
- **Verification:** **CLEAN PASS** — `python -W error verify_lepton_loading_agn.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LeptonLoadingAGNJets.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering B^2/n_pm magnetization cross-scaling, p=2,3,4 broken-power-law continuity, and synchrotron break slopes
- Formalized 20 Init-only Lean 4.36.0 theorems including pair_loading_decreases_sigma, sed_steepening_bound, and reconnection_flux_nonneg (ALL_ZERO_BAD)
