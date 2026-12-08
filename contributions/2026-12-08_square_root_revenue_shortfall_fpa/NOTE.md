# A Square-Root Revenue Shortfall in First-Price Auctions (`arXiv:2612.11418`)

- **Cycle:** `#1827` | **Contrib:** `#18338` | **Sweep:** `#19834`
- **Opportunity ID:** `OPP-2026-12-08-19864`
- **Domain:** `Algorithmic Game Theory & Auction Design (cs.GT)`
- **Python Verifier (`-W error`):** [`verify_square_root_revenue_shortfall_fpa.py`](./verify_square_root_revenue_shortfall_fpa.py) — `CHECKS=22`, `OVERALL: ALL PASS`, `CERT_SHA256=967fa868f4697f1b7c6e6b21d60ee140883b1b9dc0d42f1a57d5c1778a756e31`
- **Lean 4.36.0 Module:** [`lean/SquareRootRevenueShortfallFpa.lean`](./lean/SquareRootRevenueShortfallFpa.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes tight revenue shortfall bounds D <= min(M, h_M(E) + 2 eta) <= 2 eta + 2 sqrt(ME) in first-price auctions with continuous and discrete bids.

- Verified exact Q square-root shortfall inequalities (D - 2 eta)_+^2 <= 4 M E, discrete grid capping min(M, h_M + 2 eta), and 2-bidder attainment identities
- Formalized 20 Init-only Lean 4.36.0 theorems for continuous/discrete shortfall cap dominance, quadratic 4 s^2 identity, and grid-step monotonicity (ALL_ZERO_BAD)
