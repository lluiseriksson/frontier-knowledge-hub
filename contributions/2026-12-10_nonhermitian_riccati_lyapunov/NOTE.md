# Disorder-enhanced localization lengths in non-Hermitian random lattices (`arXiv:2612.08563`)

- **Cycle:** `#3270` | **Contrib:** `#25855` | **Sweep:** `#28841`
- **Opportunity ID:** `OPP-2026-12-10-28746`
- **Domain:** `Disordered Systems and Neural Networks (cond-mat.dis-nn)`
- **Python Verifier (`-W error`):** [`verify_nonhermitian_riccati_lyapunov.py`](./verify_nonhermitian_riccati_lyapunov.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=35e7998d9da285a45c1ee7fb5149e27961ddd0be1fc9a9c76cc65f56e598623b`
- **Lean 4.36.0 Module:** [`NonhermitianRiccatiLyapunov.lean`](./NonhermitianRiccatiLyapunov.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies non-Hermitian Riccati continued-fraction trajectory R_n = 163/68 (eq:riccati), weak-disorder localization length enhancement Delta gamma^(2) = -1/40 < 0 with lambda = 40/39 > 1 (eq:weak_gamma_general), and opposing box (-1/60) vs Laplace (24) fourth-moment signs (eq:fourth_order_balanced).

- Verified 3 exact-Q non-Hermitian lattice suites confirming Riccati continued fractions, weak-disorder Lyapunov decrease -1/40, and 4th-order moment contrast
- Formalized 20 Init-only Lean 4.36.0 theorems including spectrum_outside_band_pos, fourth_power_denom_pos, and lyapunov_decrease_sign (ALL_ZERO_BAD)
