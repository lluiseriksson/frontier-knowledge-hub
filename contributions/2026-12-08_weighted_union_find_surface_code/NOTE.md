# Improving Weighted Union-Find Decoding Toward MWPM for Near-Term Surface-Code Quantum Computing (`arXiv:2612.11609`)

- **Cycle:** `#1998` | **Contrib:** `#18509` | **Sweep:** `#20005`
- **Opportunity ID:** `OPP-2026-12-08-20035`
- **Domain:** `Quantum Error Correction & Surface Code Decoding (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_weighted_union_find_surface_code.py`](./verify_weighted_union_find_surface_code.py) — `CHECKS=13`, `OVERALL: ALL PASS`, `CERT_SHA256=e51165e80358720495b6bd9ae2a552f70c73cdb1920607038f8317046822bcb5`
- **Lean 4.36.0 Module:** [`lean/WeightedUnionFindSurfaceCode.lean`](./lean/WeightedUnionFindSurfaceCode.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Certifies log-likelihood weights ln((1-p)/p), event-driven dual jump Delta = min((w_e-g_e)/a_e) feasibility, and 3D detector graph counts (d+1)(d^2-1)/2.

- Verified 13 exact-Q surface-code detector cardinalities (d=3..13), strictly monotone LLR weights, and tight dual-growth saturation steps
- Formalized 20 Init-only Lean 4.36.0 theorems including detectorDouble_even_odd_d, growEdge_feasibility_unit, and edgeSlack_nonneg (ALL_ZERO_BAD)
