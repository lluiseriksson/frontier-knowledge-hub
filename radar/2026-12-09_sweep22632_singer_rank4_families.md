# Sweep #22632 — Exact invariant computations and Singer's conjecture for three degree families in rank four (`arXiv:2612.10830`, Cycle #2400)

- **Date:** 2026-12-09
- **Paper:** *Exact invariant computations and Singer's conjecture for three degree families in rank four*, `arXiv:2612.10830` (`Steenrod Rank-4 Coinvariants & Singer Conjecture (math.AT)`)
- **Contribution:** [#20526 — `contributions/2026-12-09_singer_rank4_families/NOTE.md`](../contributions/2026-12-09_singer_rank4_families/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22222` | **Verifier SHA-256:** `6852501cf2434b10a6355356119f1e57460569e698122f826a59622d0e4cc1d2`
- **Verification:** **CLEAN PASS** — `python -W error verify_singer_rank4_families.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SingerRank4Families.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact degree-family, GL_4(F_2) coinvariant dimension, and injective Singer transfer kernel checks
- Formalized 20 Init-only Lean 4.36.0 theorems including degGapBA_eq_twelve, degN3_nonneg, and rank_nullity_injective (ALL_ZERO_BAD)
