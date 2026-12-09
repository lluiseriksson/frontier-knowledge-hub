# Linear Response of Machine Learning Closures for Vlasov-Poisson System (`arXiv:2612.10733`)

- **Cycle:** `#2453` | **Contrib:** `#20579` | **Sweep:** `#22685`
- **Opportunity ID:** `OPP-2026-12-09-22275`
- **Domain:** `Vlasov-Poisson 3-Moment Closure Dispersion & Eigenmodes (physics.plasm-ph)`
- **Python Verifier (`-W error`):** [`verify_vlasov_three_moment_dispersion.py`](./verify_vlasov_three_moment_dispersion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7518956515c7cd6401a259fac303387ea9560b1af9b9437a5a04a0fa08de7258`
- **Lean 4.36.0 Module:** [`lean/VlasovThreeMomentDispersion.lean`](./lean/VlasovThreeMomentDispersion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies adiabatic Vlasov-Poisson 3-moment dispersion relation lam^2 = 3 + 1/k^2 > 3, zero-eigenvalue entropy mode, and trace invariance.

- Verified 3 exact-Q adiabatic 3-moment eigenvalue, trace-zero phase preservation, and acoustic sound-speed bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including disp_sq_gt_acoustic, null_eigen_scaled, and char_poly_even_neg_root (ALL_ZERO_BAD)
