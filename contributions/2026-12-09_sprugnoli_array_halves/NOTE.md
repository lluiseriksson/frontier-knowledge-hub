# On the vertical and horizontal halves of a Sprugnoli array (`arXiv:2612.09989`)

- **Cycle:** `#2738` | **Contrib:** `#22758` | **Sweep:** `#25194`
- **Opportunity ID:** `OPP-2026-12-09-25099`
- **Domain:** `Combinatorics, Riordan & Sprugnoli Array Halves (math.CO)`
- **Python Verifier (`-W error`):** [`verify_sprugnoli_array_halves.py`](./verify_sprugnoli_array_halves.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2f8585f411b516f8d266c3ec410ad0973c393085ab1e6a48d5aee4dc9f87362a`
- **Lean 4.36.0 Module:** [`lean/SprugnoliArrayHalves.lean`](./lean/SprugnoliArrayHalves.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies interlaced even/odd Sprugnoli-Riordan generation through degree 10 and Pascal vertical half V=(1/sqrt(1-4x), x*C(x)^2) up to n=8.

- Verified 3 exact-Q formal power series suites over interlaced Riordan arrays (deg 11), Pascal vertical halves (n=8), and parity involutions
- Formalized 20 Init-only Lean 4.36.0 theorems including merge_sum_identity, merge_diff_identity, and sprugnoli_subindex_diagonal (ALL_ZERO_BAD)
