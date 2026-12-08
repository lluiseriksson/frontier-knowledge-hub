# Sweep #20009 — An Efficient 1/4-Competitive Prophet Inequality for Subadditive Combinatorial Allocations (`arXiv:2612.11643`, Cycle #2002)

- **Date:** 2026-12-08
- **Paper:** *An Efficient 1/4-Competitive Prophet Inequality for Subadditive Combinatorial Allocations*, `arXiv:2612.11643` (`Algorithmic Game Theory & Online Combinatorial Allocation (cs.DS)`)
- **Contribution:** [#18513 — `contributions/2026-12-08_subadditive_prophet_quarter/NOTE.md`](../contributions/2026-12-08_subadditive_prophet_quarter/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20039` | **Verifier SHA-256:** `79231f897720b057a86fe646fccc612d46b0ecffd549c507fffdfd553284caa6`
- **Verification:** **CLEAN PASS** — `python -W error verify_subadditive_prophet_quarter.py` -> `CHECKS=260`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SubadditiveProphetQuarter.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 260 exact-Q Taylor Euler bounds, telescoping survival steps, and full 2^4x2^4 combinatorial subadditivity & monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cappedVal_le_sum, quarter_prophet_charge, and stepDrop_telescope_two (ALL_ZERO_BAD)
