# Mixed-Integer Programming with LLM-Driven Solve-Time Algorithm Design (`arXiv:2612.10892`)

- **Cycle:** `#2369` | **Contrib:** `#20105` | **Sweep:** `#22156`
- **Opportunity ID:** `OPP-2026-12-09-22186`
- **Domain:** `Mixed-Integer Programming Primal-Dual Bound Fusion & Cutting Planes (math.OC)`
- **Python Verifier (`-W error`):** [`verify_mip_bound_fusion_gap.py`](./verify_mip_bound_fusion_gap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1f84645c8eedb7a17d90484765c12b8bf4e749cc98a52ca7ce76082b47ebfcd8`
- **Lean 4.36.0 Module:** [`lean/MipBoundFusionGap.lean`](./lean/MipBoundFusionGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies MIP dual-lower / primal-upper fusion consistency L_fused <= z* <= U_fused, strict gap tightening, and binary McCormick cut enclosure.

- Verified 3 exact-Q primal-dual bound fusion, binary McCormick truth-table, and PAR-2 metric certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including fused_encloses_opt, absGap_fused_le_first, and mcCut_le_min (ALL_ZERO_BAD)
