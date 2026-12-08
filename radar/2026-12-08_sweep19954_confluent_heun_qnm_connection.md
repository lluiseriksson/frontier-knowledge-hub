# Sweep #19954 — A confluent Heun connection formula for isolating scalar quasinormal frequencies in Schwarzschild spacetime (`arXiv:2612.10931`, Cycle #1947)

- **Date:** 2026-12-08
- **Paper:** *A confluent Heun connection formula for isolating scalar quasinormal frequencies in Schwarzschild spacetime*, `arXiv:2612.10931` (`General Relativity & Special Functions (gr-qc)`)
- **Contribution:** [#18458 — `contributions/2026-12-08_confluent_heun_qnm_connection/NOTE.md`](../contributions/2026-12-08_confluent_heun_qnm_connection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19984` | **Verifier SHA-256:** `903a8a34b32f36f55d78ef49e09d91179336a736e4e468e8b2f8feba0e51f267`
- **Verification:** **CLEAN PASS** — `python -W error verify_confluent_heun_qnm_connection.py` -> `CHECKS=80`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ConfluentHeunQnmConnection.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 80 exact-Q interval bounds, Frobenius factorial pole cancellations kappa = p_N / N!, and Wronskian shear-invariance identities
- Formalized 20 Init-only Lean 4.36.0 theorems proving wronsk_antisymm, wronsk_shear_invariant, and zero_interval bounds (ALL_ZERO_BAD)
