# Kovacs memory in generalized Langevin dynamics: Signatures and timescales (`arXiv:2612.11231`)

- **Cycle:** `#2222` | **Contrib:** `#18888` | **Sweep:** `#20674`
- **Opportunity ID:** `OPP-2026-12-08-20704`
- **Domain:** `Generalized Langevin Kovacs Memory Dynamics (cond-mat.soft, cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_kovacs_gle_force_piecewise.py`](./verify_kovacs_gle_force_piecewise.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5e826b84d021c20b9574d6839a4703ec1ed96f39bf33ee5a5f4f4f96f7bf58a5`
- **Lean 4.36.0 Module:** [`lean/KovacsGleForcePiecewise.lean`](./lean/KovacsGleForcePiecewise.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies GLE Laplace susceptibility bound 0 < chi(s) <= 1/k and piecewise Kovacs quench-release impulse cancellation.

- Verified 3 exact-Q Kovacs protocol and memory kernel frequencies confirming 0 < chi(s) <= 1/k
- Formalized 20 Init-only Lean 4.36.0 theorems including chiDen_ge_k, chiDen_mono_mem, and kovacsImpulse_balanced (ALL_ZERO_BAD)
