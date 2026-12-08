# A Square-Root Revenue Shortfall in First-Price Auctions (`arXiv:2612.11418`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of continuous and discrete first-price auction shortfall bounds $D \le \min(M, h_M(E) + 2\eta) \le 2\eta + 2\sqrt{ME}$ (arXiv:2612.11418):

- Exact $\mathbb{Q}$ verification of quadratic square-root shortfall inequalities $D^2 \le 4 M E$ (continuous) and $(D - 2\eta)_+^2 \le 4 M E$ (discretization grid step $\eta$).

## Files
- `verify_square_root_revenue_shortfall_fpa.py` — pure-stdlib zero-float first-price auction verifier.
- `lean/SquareRootRevenueShortfallFpa.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
