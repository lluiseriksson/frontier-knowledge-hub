# Gaussian and Brownian limits in real-analytic dynamics of zero topological entropy (`arXiv:2612.15404`)

- **Cycle:** `#3435` | **Contrib:** `#27190` | **Sweep:** `#30341`
- **Opportunity ID:** `OPP-2026-12-11-30246`
- **Domain:** `Dynamical Systems (math.DS)`
- **Python Verifier (`-W error`):** [`verify_zero_entropy_brownian_iet.py`](./verify_zero_entropy_brownian_iet.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6be1edec7c2fb5f816b470b13127c60a9797b4ede9d15e198420c8cc298aa1ed`
- **Lean 4.36.0 Module:** [`ZeroEntropyBrownianIet.lean`](./ZeroEntropyBrownianIet.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Rauzy substitution return words matching exact 5x5 period matrix P columns (con:returnwords, con:periodmatrix), unimodular upper-left 3x3 det=1 & invariant 2x2 char poly lam^2 - 4*lam + 2 = 0, and sublinear Birkhoff growth giving h_top = 0 with Brownian scale exponent s in (1/2, 1).

- Verified 3 exact-Q interval-exchange suites confirming 5x5 Rauzy period matrix word counts, 3x3 unimodularity & 2x2 char poly, and sublinear Birkhoff ratio decay
- Formalized 20 Init-only Lean 4.36.0 theorems including unimodular_3x3_det_one, char_poly_2x2_cayley_hamilton, and invariant_2x2_det_two (ALL_ZERO_BAD)
