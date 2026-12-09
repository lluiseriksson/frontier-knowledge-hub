# Sweep #24245 — A K-theory obstruction to ranks of Ulrich bundles (`arXiv:2612.10140`, Cycle #2679)

- **Date:** 2026-12-09
- **Paper:** *A K-theory obstruction to ranks of Ulrich bundles*, `arXiv:2612.10140` (`Algebraic Geometry, Ulrich Bundles & K-Theory Obstructions (math.AG)`)
- **Contribution:** [#21914 — `contributions/2026-12-09_ulrich_bundle_k_theory/NOTE.md`](../contributions/2026-12-09_ulrich_bundle_k_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24150` | **Verifier SHA-256:** `90d3d6f119e0c4ccfccea3bd4812b8865ce0597ddf90b1dbb1a7947970e20d1e`
- **Verification:** **CLEAN PASS** — `python -W error verify_ulrich_bundle_k_theory.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UlrichBundleKTheory.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-integer/Q Ulrich rank divisibility obstructions (m=5, delta=6, M=144; m=7, delta=15, M=45) and B_3(T) reciprocal series
- Formalized 20 Init-only Lean 4.36.0 theorems including ulrich_hilbert_linear_in_rank, prime_exp_monotone_in_s, and rank_divisibility_preserves_pos (ALL_ZERO_BAD)
