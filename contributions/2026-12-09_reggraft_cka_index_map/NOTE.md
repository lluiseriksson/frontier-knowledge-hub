# RegGraft: Region-Aware Block Reuse in Diffusion Transformers (`arXiv:2612.10774`)

- **Cycle:** `#2430` | **Contrib:** `#20556` | **Sweep:** `#22662`
- **Opportunity ID:** `OPP-2026-12-09-22252`
- **Domain:** `Diffusion Transformer Block Reuse & CKA Similarity (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_reggraft_cka_index_map.py`](./verify_reggraft_cka_index_map.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9a4fd65ed88cfaa58fc0291223d2dc21d0b87e88d0dbe5383cddd7712825c412`
- **Lean 4.36.0 Module:** [`lean/ReggraftCkaIndexMap.lean`](./lean/ReggraftCkaIndexMap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Lagrange Cauchy-Schwarz CKA bound ||X^T Y||^2 <= ||X||^2 ||Y||^2, collinear attainment, and stride-preserving block graft maps.

- Verified 3 exact-Q linear CKA Cauchy-Schwarz bound, region-graft bijection, and prefix weight norm retention checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cka_defect_lagrange, cka_defect_collinear, and graft_map_roundtrip (ALL_ZERO_BAD)
