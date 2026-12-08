# A confluent Heun connection formula for isolating scalar quasinormal frequencies in Schwarzschild spacetime (`arXiv:2612.10931`)

- **Cycle:** `#1947` | **Contrib:** `#18458` | **Sweep:** `#19954`
- **Opportunity ID:** `OPP-2026-12-08-19984`
- **Domain:** `General Relativity & Special Functions (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_confluent_heun_qnm_connection.py`](./verify_confluent_heun_qnm_connection.py) — `CHECKS=80`, `OVERALL: ALL PASS`, `CERT_SHA256=903a8a34b32f36f55d78ef49e09d91179336a736e4e468e8b2f8feba0e51f267`
- **Lean 4.36.0 Module:** [`lean/ConfluentHeunQnmConnection.lean`](./lean/ConfluentHeunQnmConnection.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives an exact confluent Heun connection formula isolating simple Schwarzschild quasinormal connection zeros in 2/5 < t < 69/70 + eps/2 across eps in [0, 10^{-3}].

- Verified 80 exact-Q interval bounds, Frobenius factorial pole cancellations kappa = p_N / N!, and Wronskian shear-invariance identities
- Formalized 20 Init-only Lean 4.36.0 theorems proving wronsk_antisymm, wronsk_shear_invariant, and zero_interval bounds (ALL_ZERO_BAD)
