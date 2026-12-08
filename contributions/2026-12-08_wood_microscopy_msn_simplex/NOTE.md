# Pretrained Vision Transformers for Wood Microscopy via Masked Siamese Networks (`arXiv:2612.11327`)

- **Cycle:** `#2184` | **Contrib:** `#18850` | **Sweep:** `#20636`
- **Opportunity ID:** `OPP-2026-12-08-20666`
- **Domain:** `Masked Siamese ViTs & Balanced Species Classification (cs.LG, cs.CV)`
- **Python Verifier (`-W error`):** [`verify_wood_microscopy_msn_simplex.py`](./verify_wood_microscopy_msn_simplex.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=abc3c9e3532d0f7dc12b82ad093a572d0040eb59475b4ee5a32952f1e34e431d`
- **Lean 4.36.0 Module:** [`lean/WoodMicroscopyMsnSimplex.lean`](./lean/WoodMicroscopyMsnSimplex.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Masked Siamese mean prototype simplex closure sum p_bar = 1, quadratic uniform regularizer bounds, and macro balanced accuracy.

- Verified 3 exact-Q multi-view probability poolings on the K-simplex and species-balanced recall metrics
- Formalized 20 Init-only Lean 4.36.0 theorems including pool2_uniform, speciesErr_nonneg, and msnQuadReg_shift (ALL_ZERO_BAD)
