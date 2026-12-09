# Exact invariant computations and Singer's conjecture for three degree families in rank four (`arXiv:2612.10830`)

- **Cycle:** `#2400` | **Contrib:** `#20526` | **Sweep:** `#22632`
- **Opportunity ID:** `OPP-2026-12-09-22222`
- **Domain:** `Steenrod Rank-4 Coinvariants & Singer Conjecture (math.AT)`
- **Python Verifier (`-W error`):** [`verify_singer_rank4_families.py`](./verify_singer_rank4_families.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6852501cf2434b10a6355356119f1e57460569e698122f826a59622d0e4cc1d2`
- **Lean 4.36.0 Module:** [`lean/SingerRank4Families.lean`](./lean/SingerRank4Families.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rank-4 Steenrod coinvariant degree families A_r, B_r, N_{r,s,u} with degB - degA = 12*2^r and injective Singer transfer ker(Tr_4) = 0.

- Verified 3 exact degree-family, GL_4(F_2) coinvariant dimension, and injective Singer transfer kernel checks
- Formalized 20 Init-only Lean 4.36.0 theorems including degGapBA_eq_twelve, degN3_nonneg, and rank_nullity_injective (ALL_ZERO_BAD)
