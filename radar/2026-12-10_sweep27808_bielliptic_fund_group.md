# Sweep #27808 — The Fundamental Group of a Complex Bielliptic Surface (`arXiv:2612.08987`, Cycle #3127)

- **Date:** 2026-12-10
- **Paper:** *The Fundamental Group of a Complex Bielliptic Surface*, `arXiv:2612.08987` (`Algebraic Geometry (math.AG)`)
- **Contribution:** [#25017 — `contributions/2026-12-10_bielliptic_fund_group/NOTE.md`](../contributions/2026-12-10_bielliptic_fund_group/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27713` | **Verifier SHA-256:** `f24ac6d92a9904a8bf432ea34884c553e6919b6b0e15dd6535e003b850f443ee`
- **Verification:** **CLEAN PASS** — `python -W error verify_bielliptic_fund_group.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BiellipticFundGroup.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact integer-matrix suites confirming M_omega^3 = M_i^4 = M_{-omega}^6 = I_2, det = 1, cyclotomic characteristic equations, and all 7 Bagnera-de Franchis group orders
- Formalized 20 Init-only Lean 4.36.0 theorems including omega_cube_eigen_action, omega_char_poly_entry00, and bdf_c3_squared_order_nine (ALL_ZERO_BAD)
