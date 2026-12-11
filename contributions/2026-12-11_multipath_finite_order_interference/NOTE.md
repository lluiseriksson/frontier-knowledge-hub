# Multipath Interference of Every Finite Order with Commuting Arm Controls (`arXiv:2612.17141`)

- **Cycle:** `#3588` | **Contrib:** `#27703` | **Sweep:** `#30939`
- **Opportunity ID:** `OPP-2026-12-11-30399`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_multipath_finite_order_interference.py`](./verify_multipath_finite_order_interference.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=713f0d7f1d983b0199ae08923ad3724f1feeba8b36cb5b9cd0f9c8da10da290b`
- **Lean 4.36.0 Module:** [`MultipathFiniteOrderInterference.lean`](./MultipathFiniteOrderInterference.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies finite-order Sorkin interference models on Hermitian-plus-higher-order cones (prop:mobius, eq:VX, eq:charges): exact Boolean Mobius inversion Q_I, dim(V_X) = n^2 + 2n*(2^{n-1} - n), and U(1)^{N-1} zero-sum phase charges -(m-1) + (m-1) = 0.

- Verified 3 exact-Q foundational-interference suites confirming Boolean Mobius inversion, V_X dimension counts (15 at n=3, 48 at n=4), and gauge charge balance
- Formalized 20 Init-only Lean 4.36.0 theorems including sorkin_charge_balance_zero, mobius_inversion_three_pair, and sorkin_space_dim_n4 (ALL_ZERO_BAD)
