# Noise-Aware Simulation and Finite-Check Analysis of Local-Operations Quantum Secret Sharing (`arXiv:2612.10926`)

- **Cycle:** `#1944` | **Contrib:** `#18455` | **Sweep:** `#19951`
- **Opportunity ID:** `OPP-2026-12-08-19981`
- **Domain:** `Quantum Cryptography & Secret Sharing (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_quantum_secret_sharing_depolarizing.py`](./verify_quantum_secret_sharing_depolarizing.py) — `CHECKS=354`, `OVERALL: ALL PASS`, `CERT_SHA256=2de3136a6dab2940c31b6bd164d73af7e429960dec655993cc9cdcd767e83106`
- **Lean 4.36.0 Module:** [`lean/QuantumSecretSharingDepolarizing.lean`](./lean/QuantumSecretSharingDepolarizing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives exact depolarizing finite-check detection rate q_ch(d,n,p) = ((d-1)/d)[1 - (1-p)^n], maximally mixed single-party marginals I_d/d, and channel composition laws.

- Verified 354 exact-Q finite-check detection increments, depolarizing semigroup compositions E_{p1}(E_{p2}) = E_{p_eff}, and cyclic marginal bijections
- Formalized 20 Init-only Lean 4.36.0 theorems proving depol_trace_conserved, depol_semigroup_compose, and bernoulli_complement_power_bound (ALL_ZERO_BAD)
