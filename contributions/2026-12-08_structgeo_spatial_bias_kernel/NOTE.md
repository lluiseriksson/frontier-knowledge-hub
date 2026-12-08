# StructGeo: Beyond Element Similarity via Scene Structure Consistency for UAV-Satellite Geo-Localization (`arXiv:2612.11223`)

- **Cycle:** `#2248` | **Contrib:** `#19184` | **Sweep:** `#21145`
- **Opportunity ID:** `OPP-2026-12-08-21175`
- **Domain:** `UAV-Satellite Cross-View Graph Transformers (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_structgeo_spatial_bias_kernel.py`](./verify_structgeo_spatial_bias_kernel.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9afb64b9ba223b02c4e12a8004fb850dd1e696cb91d2666556ad84f8e8abde77`
- **Lean 4.36.0 Module:** [`lean/StructgeoSpatialBiasKernel.lean`](./lean/StructgeoSpatialBiasKernel.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies StructGeo Euclidean spatial bias bounds -gamma <= gamma*b_ij <= 0, scale-equivariant quadratic distances, and semantic-spatial logit sandwich.

- Verified 3 exact-Q UAV-Satellite node layouts confirming symmetric [-1, 0] spatial bias matrices and joint relation bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including pairDist2_scale, jointLogitNum_le_sem, and jointLogitNum_ge_floor (ALL_ZERO_BAD)
