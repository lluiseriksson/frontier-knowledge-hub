# Sweep #23163 — Non-perturbative QCD inputs for axion phenomenology: status and perspectives (`arXiv:2612.10674`, Cycle #2487)

- **Date:** 2026-12-09
- **Paper:** *Non-perturbative QCD inputs for axion phenomenology: status and perspectives*, `arXiv:2612.10674` (`Lattice QCD Topological Susceptibility & Axion Cosmology (hep-lat, hep-ph)`)
- **Contribution:** [#20992 — `contributions/2026-12-09_qcd_axion_cumulant_kurtosis/NOTE.md`](../contributions/2026-12-09_qcd_axion_cumulant_kurtosis/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22689` | **Verifier SHA-256:** `04f7d7e30f07ac7ab50cd769896103a03ae430c9cfe5b6cd6a43bdc095a30fe6`
- **Verification:** **CLEAN PASS** — `python -W error verify_qcd_axion_cumulant_kurtosis.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QcdAxionCumulantKurtosis.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q topological cumulant b2, dilute-instanton gas b2=-1/12, and theta-even free-energy expansion checks
- Formalized 20 Init-only Lean 4.36.0 theorems including diga_cumulant_exact, free_energy_quartic_even, and axion_mass_pos (ALL_ZERO_BAD)
