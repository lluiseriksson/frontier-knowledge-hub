# Mutation-Invariant Radical Pairings for Skew-Symmetrizable Matrices (`arXiv:2612.09602`)

- **Cycle:** `#2887` | **Contrib:** `#23652` | **Sweep:** `#26233`
- **Opportunity ID:** `OPP-2026-12-10-26138`
- **Domain:** `Cluster Algebras & Combinatorial Representation Theory (math.RT)`
- **Python Verifier (`-W error`):** [`verify_mutation_radical_pairings.py`](./verify_mutation_radical_pairings.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=05e7e21149ec42bcee613bff56c642fa6a54d7967a70ed7f0f6285db7ba65a22`
- **Lean 4.36.0 Module:** [`MutationRadicalPairings.lean`](./MutationRadicalPairings.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Zhang Tang-type companion determinant delta(B) = det S(B) (mod 4) across 5-step Fomin-Zelevinsky cluster mutations, fixed-symmetrizer 2-adic ranges, and 3-cycle symmetrizer telescoping.

- Verified 3 exact integer/cluster-mutation suites with D = diag(1,2,1) preserving delta(B) = 2 (mod 4), edge valuation U_D=1,3 classification, and signed cycle telescoping
- Formalized 20 Init-only Lean 4.36.0 theorems including fz_pos_neg_decomp, cycle_3_symmetrizer_telescope, and detS3_mod4_step (ALL_ZERO_BAD)
