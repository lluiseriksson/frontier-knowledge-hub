# The Fundamental Group of a Complex Bielliptic Surface (`arXiv:2612.08987`)

- **Cycle:** `#3127` | **Contrib:** `#25017` | **Sweep:** `#27808`
- **Opportunity ID:** `OPP-2026-12-10-27713`
- **Domain:** `Algebraic Geometry (math.AG)`
- **Python Verifier (`-W error`):** [`verify_bielliptic_fund_group.py`](./verify_bielliptic_fund_group.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f24ac6d92a9904a8bf432ea34884c553e6919b6b0e15dd6535e003b850f443ee`
- **Lean 4.36.0 Module:** [`BiellipticFundGroup.lean`](./BiellipticFundGroup.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies explicit SL_2(Z) Eisenstein & Gaussian monodromy matrices eqs 40-42 of orders 3, 4, 6, cyclotomic annihilators, and Bagnera-de Franchis cyclic section orders.

- Verified 3 exact integer-matrix suites confirming M_omega^3 = M_i^4 = M_{-omega}^6 = I_2, det = 1, cyclotomic characteristic equations, and all 7 Bagnera-de Franchis group orders
- Formalized 20 Init-only Lean 4.36.0 theorems including omega_cube_eigen_action, omega_char_poly_entry00, and bdf_c3_squared_order_nine (ALL_ZERO_BAD)
