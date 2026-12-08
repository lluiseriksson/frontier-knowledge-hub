# Sweep #21145 — StructGeo: Beyond Element Similarity via Scene Structure Consistency for UAV-Satellite Geo-Localization (`arXiv:2612.11223`, Cycle #2248)

- **Date:** 2026-12-08
- **Paper:** *StructGeo: Beyond Element Similarity via Scene Structure Consistency for UAV-Satellite Geo-Localization*, `arXiv:2612.11223` (`UAV-Satellite Cross-View Graph Transformers (cs.CV)`)
- **Contribution:** [#19184 — `contributions/2026-12-08_structgeo_spatial_bias_kernel/NOTE.md`](../contributions/2026-12-08_structgeo_spatial_bias_kernel/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21175` | **Verifier SHA-256:** `9afb64b9ba223b02c4e12a8004fb850dd1e696cb91d2666556ad84f8e8abde77`
- **Verification:** **CLEAN PASS** — `python -W error verify_structgeo_spatial_bias_kernel.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StructgeoSpatialBiasKernel.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q UAV-Satellite node layouts confirming symmetric [-1, 0] spatial bias matrices and joint relation bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including pairDist2_scale, jointLogitNum_le_sem, and jointLogitNum_ge_floor (ALL_ZERO_BAD)
