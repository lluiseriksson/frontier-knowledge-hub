# From quantum to classical evolution of the early universe (`arXiv:2612.10900`)

- **Cycle:** `#2364` | **Contrib:** `#20100` | **Sweep:** `#22151`
- **Opportunity ID:** `OPP-2026-12-09-22181`
- **Domain:** `Quantum-to-Classical Early-Universe Friedmann Dynamics (gr-qc, quant-ph)`
- **Python Verifier (`-W error`):** [`verify_friedmann_conformal_bounce.py`](./verify_friedmann_conformal_bounce.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0bd10c16561bd43ee4d5ebd014747a3567c91d8d5b00b55a6dfa3b525994f41c`
- **Lean 4.36.0 Module:** [`lean/FriedmannConformalBounce.lean`](./lean/FriedmannConformalBounce.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies conformal Friedmann constraint factorization a^2*(C*rho*a^2 - kappa) >= 0, open-universe nonnegativity, and ADM Hamiltonian vanishing.

- Verified 3 exact-Q Friedmann classical turning-point, ADM constraint vanishing, and radiation-era invariance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including friedRHS_factor, friedRHS_open_nonneg, and admHam_vanish (ALL_ZERO_BAD)
