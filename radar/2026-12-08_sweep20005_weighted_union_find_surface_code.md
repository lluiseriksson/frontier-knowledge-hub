# Sweep #20005 — Improving Weighted Union-Find Decoding Toward MWPM for Near-Term Surface-Code Quantum Computing (`arXiv:2612.11609`, Cycle #1998)

- **Date:** 2026-12-08
- **Paper:** *Improving Weighted Union-Find Decoding Toward MWPM for Near-Term Surface-Code Quantum Computing*, `arXiv:2612.11609` (`Quantum Error Correction & Surface Code Decoding (quant-ph)`)
- **Contribution:** [#18509 — `contributions/2026-12-08_weighted_union_find_surface_code/NOTE.md`](../contributions/2026-12-08_weighted_union_find_surface_code/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20035` | **Verifier SHA-256:** `e51165e80358720495b6bd9ae2a552f70c73cdb1920607038f8317046822bcb5`
- **Verification:** **CLEAN PASS** — `python -W error verify_weighted_union_find_surface_code.py` -> `CHECKS=13`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WeightedUnionFindSurfaceCode.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 13 exact-Q surface-code detector cardinalities (d=3..13), strictly monotone LLR weights, and tight dual-growth saturation steps
- Formalized 20 Init-only Lean 4.36.0 theorems including detectorDouble_even_odd_d, growEdge_feasibility_unit, and edgeSlack_nonneg (ALL_ZERO_BAD)
