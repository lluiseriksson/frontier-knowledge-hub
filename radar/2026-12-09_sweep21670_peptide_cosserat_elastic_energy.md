# Sweep #21670 — Chirality and Diameter Selection in Peptide Nanotubes Arising from Microscopic Lattice Shear (`arXiv:2612.10997`, Cycle #2328)

- **Date:** 2026-12-09
- **Paper:** *Chirality and Diameter Selection in Peptide Nanotubes Arising from Microscopic Lattice Shear*, `arXiv:2612.10997` (`Peptide Nanotube Cosserat Elasticity (cond-mat.soft)`)
- **Contribution:** [#19674 — `contributions/2026-12-09_peptide_cosserat_elastic_energy/NOTE.md`](../contributions/2026-12-09_peptide_cosserat_elastic_energy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21700` | **Verifier SHA-256:** `65714ea4d6a5a8a7d895ccf2d0329359a96f27e95fdca2d74423471f489fd1f6`
- **Verification:** **CLEAN PASS** — `python -W error verify_peptide_cosserat_elastic_energy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PeptideCosseratElasticEnergy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q peptide elastic energy densities confirming ground-state uniqueness and Cosserat orthonormal frame rate invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including cosseratE2_zero_unique, cosseratE2_twist_symm, and darBilinear_onthonormal (ALL_ZERO_BAD)
