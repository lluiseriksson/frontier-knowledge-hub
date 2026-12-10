# Sweep #26233 — Mutation-Invariant Radical Pairings for Skew-Symmetrizable Matrices (`arXiv:2612.09602`, Cycle #2887)

- **Date:** 2026-12-10
- **Paper:** *Mutation-Invariant Radical Pairings for Skew-Symmetrizable Matrices*, `arXiv:2612.09602` (`Cluster Algebras & Combinatorial Representation Theory (math.RT)`)
- **Contribution:** [#23652 — `contributions/2026-12-10_mutation_invariant_radical_pairings/NOTE.md`](../contributions/2026-12-10_mutation_invariant_radical_pairings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26138` | **Verifier SHA-256:** `05e7e21149ec42bcee613bff56c642fa6a54d7967a70ed7f0f6285db7ba65a22`
- **Verification:** **CLEAN PASS** — `python -W error verify_mutation_radical_pairings.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MutationRadicalPairings.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact integer/cluster-mutation suites with D = diag(1,2,1) preserving delta(B) = 2 (mod 4), edge valuation U_D=1,3 classification, and signed cycle telescoping
- Formalized 20 Init-only Lean 4.36.0 theorems including fz_pos_neg_decomp, cycle_3_symmetrizer_telescope, and detS3_mod4_step (ALL_ZERO_BAD)
