# State preparation by Grover-type amplification in dimension-reducing Hilbert spaces (`arXiv:2612.11332`)

- **Cycle:** `#1850` | **Contrib:** `#18361` | **Sweep:** `#19857`
- **Opportunity ID:** `OPP-2026-12-08-19887`
- **Domain:** `Quantum Algorithms & Amplitude Amplification (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_grover_amplification_dim_reducing.py`](./verify_grover_amplification_dim_reducing.py) — `CHECKS=92`, `OVERALL: ALL PASS`, `CERT_SHA256=25b9e32b22f9a164c67b416dd91803d4aad9ff0adb852c0c7396c27d7161ffc8`
- **Lean 4.36.0 Module:** [`lean/GroverAmplificationDimReducing.lean`](./lean/GroverAmplificationDimReducing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves suffix-subspace preparation bounds (<= n-1 R_y, <= n(n-1)/2 H), Grover linear angle advance |(k|.)| <= (2m+1) sin theta_k, and exact [L, U] phase-tuning feasibility.

- Verified exact Q Pythagorean SO(2) Grover iterations, double-angle phase advance, amplitude upper bound (2m+1) sin theta_k, and closed phase-tuning interval feasibility
- Formalized 20 Init-only Lean 4.36.0 theorems for suffix gate bounds, Pythagorean unit-circle norms, SO(2) norm preservation, and tuning interval midpoints (ALL_ZERO_BAD)
