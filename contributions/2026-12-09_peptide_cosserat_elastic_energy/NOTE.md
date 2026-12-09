# Chirality and Diameter Selection in Peptide Nanotubes Arising from Microscopic Lattice Shear (`arXiv:2612.10997`)

- **Cycle:** `#2328` | **Contrib:** `#19674` | **Sweep:** `#21670`
- **Opportunity ID:** `OPP-2026-12-09-21700`
- **Domain:** `Peptide Nanotube Cosserat Elasticity (cond-mat.soft)`
- **Python Verifier (`-W error`):** [`verify_peptide_cosserat_elastic_energy.py`](./verify_peptide_cosserat_elastic_energy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=65714ea4d6a5a8a7d895ccf2d0329359a96f27e95fdca2d74423471f489fd1f6`
- **Lean 4.36.0 Module:** [`lean/PeptideCosseratElasticEnergy.lean`](./lean/PeptideCosseratElasticEnergy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies peptide Cosserat elastic free energy F_elastic >= 0 and global equilibrium uniqueness (om, kap, eps) = (om0, 0, 0) for positive moduli.

- Verified 3 exact-Q peptide elastic energy densities confirming ground-state uniqueness and Cosserat orthonormal frame rate invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including cosseratE2_zero_unique, cosseratE2_twist_symm, and darBilinear_onthonormal (ALL_ZERO_BAD)
