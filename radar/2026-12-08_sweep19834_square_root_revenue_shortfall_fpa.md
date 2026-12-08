# Sweep #19834 — A Square-Root Revenue Shortfall in First-Price Auctions (`arXiv:2612.11418`, Cycle #1827)

- **Date:** 2026-12-08
- **Paper:** *A Square-Root Revenue Shortfall in First-Price Auctions*, `arXiv:2612.11418` (`Algorithmic Game Theory & Auction Design (cs.GT)`)
- **Contribution:** [#18338 — `contributions/2026-12-08_square_root_revenue_shortfall_fpa/NOTE.md`](../contributions/2026-12-08_square_root_revenue_shortfall_fpa/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19864` | **Verifier SHA-256:** `967fa868f4697f1b7c6e6b21d60ee140883b1b9dc0d42f1a57d5c1778a756e31`
- **Verification:** **CLEAN PASS** — `python -W error verify_square_root_revenue_shortfall_fpa.py` -> `CHECKS=22`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SquareRootRevenueShortfallFpa.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q square-root shortfall inequalities (D - 2 eta)_+^2 <= 4 M E, discrete grid capping min(M, h_M + 2 eta), and 2-bidder attainment identities
- Formalized 20 Init-only Lean 4.36.0 theorems for continuous/discrete shortfall cap dominance, quadratic 4 s^2 identity, and grid-step monotonicity (ALL_ZERO_BAD)
