# Multiscale magnetometry reveals ferrimagnetism in single-crystalline flakes of a two-dimensional metal-organic framework (`arXiv:2612.15430`)

- **Cycle:** `#3413` | **Contrib:** `#26783` | **Sweep:** `#29874`
- **Opportunity ID:** `OPP-2026-12-10-29779`
- **Domain:** `Materials Science (cond-mat.mtrl-sci)`
- **Python Verifier (`-W error`):** [`verify_mof_ferrimagnet_magnetometry.py`](./verify_mof_ferrimagnet_magnetometry.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a4f066435e4d5884c724d691f1f19fb4a4e6e81ea3b280fb21fe7fa11693770a`
- **Lean 4.36.0 Module:** [`MofFerrimagnetMagnetometry.lean`](./MofFerrimagnetMagnetometry.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies two-sublattice mixed-valence Fe^II/Fe^III Neel ferrimagnetic net moment |M_B - M_A| = 1 mu_B > 0 in [N(CH3)4]2[Fe2CA3], easy-axis Stoner-Wohlfarth anisotropy barrier & edge coercivity enhancement, and SNVM Zeeman splitting f_+ + f_- = 2D, f_+ - f_- = 2 gamma_NV B_z.

- Verified 3 exact-Q 2D MOF ferrimagnetism suites confirming uncompensated Neel sublattice moment, edge coercivity enhancement, and SNVM Zeeman invariants
- Formalized 20 Init-only Lean 4.36.0 theorems including anisotropy_barrier_nonneg, nv_zeeman_splitting_diff, and edge_coercivity_exceeds_bulk (ALL_ZERO_BAD)
