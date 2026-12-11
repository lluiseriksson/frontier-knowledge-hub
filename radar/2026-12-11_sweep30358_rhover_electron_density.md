# Sweep #30358 — Learning Electron Densities for Quantum-Informed Modeling of Biological Systems (`arXiv:2612.17340`, Cycle #3452)

- **Date:** 2026-12-11
- **Paper:** *Learning Electron Densities for Quantum-Informed Modeling of Biological Systems*, `arXiv:2612.17340` (`Chemical Physics (physics.chem-ph); Machine Learning (cs.LG); Biomolecules (q-bio.BM)`)
- **Contribution:** [#27207 — `contributions/2026-12-11_rhover_electron_density/NOTE.md`](../contributions/2026-12-11_rhover_electron_density/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30263` | **Verifier SHA-256:** `92ff8df3e887b100dd87ae7a5aa733c91defff3ac7d3b0647116ff47ffe85a01`
- **Verification:** **CLEAN PASS** — `python -W error verify_rhover_electron_density.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RhoverElectronDensity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q electron-density suites confirming Hirshfeld total-charge conservation, exact NMAE scale invariance & pseudopotential bounds, and virial energy partitioning
- Formalized 20 Init-only Lean 4.36.0 theorems including hirshfeld_charge_conservation_two, nmae_scale_invariance_cross, and virial_twice_kinetic (ALL_ZERO_BAD)
