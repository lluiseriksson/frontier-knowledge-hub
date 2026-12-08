# Reversing piles of two cards by adjacent transpositions: values of OEIS A013927 up to n=27 (`arXiv:2612.11309`)

- **Cycle:** `#1852` | **Contrib:** `#18363` | **Sweep:** `#19859`
- **Opportunity ID:** `OPP-2026-12-08-19889`
- **Domain:** `Enumerative Combinatorics & Sorting (math.CO)`
- **Python Verifier (`-W error`):** [`verify_reversing_piles_adjacent_transpositions.py`](./verify_reversing_piles_adjacent_transpositions.py) — `CHECKS=67`, `OVERALL: ALL PASS`, `CERT_SHA256=dad9d3949cbae1ac54b78584da51c4c4b1d3311cf40170b502b366b103daf0a0`
- **Lean 4.36.0 Module:** [`lean/ReversingPilesAdjacentTranspositions.lean`](./lean/ReversingPilesAdjacentTranspositions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Winkler lower bound a(n) >= ceil(n(2n-1)/3), mod-3 residue tightness characterization n != 1 mod 3, and potential balance Delta Psi = -3 + lam(z) + lam(w).

- Verified exact integer Winkler bounds up to n=27, mod-3 exact divisibility iff n != 1 mod 3, half-integer potential deltas [-3, -1], and perfect move invariants
- Formalized 20 Init-only Lean 4.36.0 theorems for Winkler bound divisibility mod 3, potential delta [-3,-1] bounds, and a(27)>=477 check (ALL_ZERO_BAD)
