# Sweep #22662 — RegGraft: Region-Aware Block Reuse in Diffusion Transformers (`arXiv:2612.10774`, Cycle #2430)

- **Date:** 2026-12-09
- **Paper:** *RegGraft: Region-Aware Block Reuse in Diffusion Transformers*, `arXiv:2612.10774` (`Diffusion Transformer Block Reuse & CKA Similarity (cs.LG)`)
- **Contribution:** [#20556 — `contributions/2026-12-09_reggraft_cka_index_map/NOTE.md`](../contributions/2026-12-09_reggraft_cka_index_map/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22252` | **Verifier SHA-256:** `9a4fd65ed88cfaa58fc0291223d2dc21d0b87e88d0dbe5383cddd7712825c412`
- **Verification:** **CLEAN PASS** — `python -W error verify_reggraft_cka_index_map.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ReggraftCkaIndexMap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q linear CKA Cauchy-Schwarz bound, region-graft bijection, and prefix weight norm retention checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cka_defect_lagrange, cka_defect_collinear, and graft_map_roundtrip (ALL_ZERO_BAD)
