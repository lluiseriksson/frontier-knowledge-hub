# A Sharp Dalang Condition for Time-Space Fractional SPDEs Driven by Fractional Gaussian Noise (`arXiv:2612.09631`)

- **Cycle:** `#2877` | **Contrib:** `#23642` | **Sweep:** `#26223`
- **Opportunity ID:** `OPP-2026-12-10-26128`
- **Domain:** `Stochastic PDEs & Harmonic Analysis, Time-Space Fractional SPDEs (math.PR)`
- **Python Verifier (`-W error`):** [`verify_sharp_dalang_spde.py`](./verify_sharp_dalang_spde.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e6735597ed174547f121a132e74bb99c400dfd4fe0ba44be9c349c0eed070290`
- **Lean 4.36.0 Module:** [`SharpDalangFractionalSPDE.lean`](./SharpDalangFractionalSPDE.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact equivalence (2*theta - N)*alpha > theta <-> N < theta*(2 - 1/alpha), maximal dimension N_max = ceil(theta*gamma_alpha) - 1, and variance scaling kappa = 2*alpha - 1 - alpha*N/theta.

- Verified 3 exact-Q suites covering sharp Dalang regimes, N_max thresholds (N_max=5 at (3/2,4)), classical 1D SHE kappa=1/2, and Hurst coupling alpha > 1 - H
- Formalized 20 Init-only Lean 4.36.0 theorems including master_dalang_iff, dalang_half_alpha_barrier, and gamma_alpha_lt_three_halves (ALL_ZERO_BAD)
