# Concentration and oscillations in an irreversible Lifshitz-Slyozov model (`arXiv:2612.08896`)

- **Cycle:** `#3162` | **Contrib:** `#25417` | **Sweep:** `#28288`
- **Opportunity ID:** `OPP-2026-12-10-28193`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_lifshitz_slyozov_irreversible.py`](./verify_lifshitz_slyozov_irreversible.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3e314fa2c4fb968912dd4f7f2aa34bb6dc84758dbf5aff4601d7d9beb5c43af5`
- **Lean 4.36.0 Module:** [`LifshitzSlyozovIrreversible.lean`](./LifshitzSlyozovIrreversible.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies monomer-cluster total mass conservation under zero incoming boundary flux eq: system boundary condition, implicit Lyapunov decay H(t) + (1/2) int D <= H(s) lem: concentration simple lyapun, and W_1 concentration.

- Verified 3 exact-Q coagulation-fragmentation suites confirming probability/total-mass conservation, strict Lyapunov relaxation decay, and W_1 distance contraction toward x_inf
- Formalized 20 Init-only Lean 4.36.0 theorems including lyapunov_half_dissipation, mass_balance_monomer_cluster, and implicit_step_relaxation_sq (ALL_ZERO_BAD)
