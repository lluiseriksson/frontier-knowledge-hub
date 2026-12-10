# Sweep #27798 — Endpoint Hardy Inequalities on the Infinite Torus (`arXiv:2612.09005`, Cycle #3117)

- **Date:** 2026-12-10
- **Paper:** *Endpoint Hardy Inequalities on the Infinite Torus*, `arXiv:2612.09005` (`Functional Analysis (math.FA)`)
- **Contribution:** [#25007 — `contributions/2026-12-10_infinite_torus_hardy/NOTE.md`](../contributions/2026-12-10_infinite_torus_hardy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27703` | **Verifier SHA-256:** `1b481f81a0178e207d99ba9b4c5a74b1c31c98c1f4e3012cd7bb238d18579928`
- **Verification:** **CLEAN PASS** — `python -W error verify_infinite_torus_hardy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true InfiniteTorusHardy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q infinite-torus Hardy suites confirming Parseval domination of Helson sum, block-weight spectral gap <= 1/2, and exact finite geometric product convergence
- Formalized 20 Init-only Lean 4.36.0 theorems including block_weight_nonzero_first, geometric_series_finite_telescoping, and helson_weight_denom_ge_one (ALL_ZERO_BAD)
