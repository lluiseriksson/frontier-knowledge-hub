# Sweep #19859 — Reversing piles of two cards by adjacent transpositions: values of OEIS A013927 up to n=27 (`arXiv:2612.11309`, Cycle #1852)

- **Date:** 2026-12-08
- **Paper:** *Reversing piles of two cards by adjacent transpositions: values of OEIS A013927 up to n=27*, `arXiv:2612.11309` (`Enumerative Combinatorics & Sorting (math.CO)`)
- **Contribution:** [#18363 — `contributions/2026-12-08_reversing_piles_adjacent_transpositions/NOTE.md`](../contributions/2026-12-08_reversing_piles_adjacent_transpositions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19889` | **Verifier SHA-256:** `dad9d3949cbae1ac54b78584da51c4c4b1d3311cf40170b502b366b103daf0a0`
- **Verification:** **CLEAN PASS** — `python -W error verify_reversing_piles_adjacent_transpositions.py` -> `CHECKS=67`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ReversingPilesAdjacentTranspositions.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact integer Winkler bounds up to n=27, mod-3 exact divisibility iff n != 1 mod 3, half-integer potential deltas [-3, -1], and perfect move invariants
- Formalized 20 Init-only Lean 4.36.0 theorems for Winkler bound divisibility mod 3, potential delta [-3,-1] bounds, and a(27)>=477 check (ALL_ZERO_BAD)
