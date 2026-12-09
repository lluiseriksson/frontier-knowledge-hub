# Non-perturbative QCD inputs for axion phenomenology: status and perspectives (`arXiv:2612.10674`)

- **Cycle:** `#2487` | **Contrib:** `#20992` | **Sweep:** `#23163`
- **Opportunity ID:** `OPP-2026-12-09-22689`
- **Domain:** `Lattice QCD Topological Susceptibility & Axion Cosmology (hep-lat, hep-ph)`
- **Python Verifier (`-W error`):** [`verify_qcd_axion_cumulant_kurtosis.py`](./verify_qcd_axion_cumulant_kurtosis.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=04f7d7e30f07ac7ab50cd769896103a03ae430c9cfe5b6cd6a43bdc095a30fe6`
- **Lean 4.36.0 Module:** [`lean/QcdAxionCumulantKurtosis.lean`](./lean/QcdAxionCumulantKurtosis.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies topological susceptibility chi = <Q^2>/V >= 0, dilute-instanton kurtosis ratio b2 = -1/12, and axion quartic mass-coupling relation.

- Verified 3 exact-Q topological cumulant b2, dilute-instanton gas b2=-1/12, and theta-even free-energy expansion checks
- Formalized 20 Init-only Lean 4.36.0 theorems including diga_cumulant_exact, free_energy_quartic_even, and axion_mass_pos (ALL_ZERO_BAD)
