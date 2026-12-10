# Sweep #25194 — On the vertical and horizontal halves of a Sprugnoli array (`arXiv:2612.09989`, Cycle #2738)

- **Date:** 2026-12-09
- **Paper:** *On the vertical and horizontal halves of a Sprugnoli array*, `arXiv:2612.09989` (`Combinatorics, Riordan & Sprugnoli Array Halves (math.CO)`)
- **Contribution:** [#22758 — `contributions/2026-12-09_sprugnoli_array_halves/NOTE.md`](../contributions/2026-12-09_sprugnoli_array_halves/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25099` | **Verifier SHA-256:** `2f8585f411b516f8d266c3ec410ad0973c393085ab1e6a48d5aee4dc9f87362a`
- **Verification:** **CLEAN PASS** — `python -W error verify_sprugnoli_array_halves.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SprugnoliArrayHalves.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q formal power series suites over interlaced Riordan arrays (deg 11), Pascal vertical halves (n=8), and parity involutions
- Formalized 20 Init-only Lean 4.36.0 theorems including merge_sum_identity, merge_diff_identity, and sprugnoli_subindex_diagonal (ALL_ZERO_BAD)
