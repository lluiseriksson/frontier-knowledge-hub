# Sweep #28288 — Concentration and oscillations in an irreversible Lifshitz-Slyozov model (`arXiv:2612.08896`, Cycle #3162)

- **Date:** 2026-12-10
- **Paper:** *Concentration and oscillations in an irreversible Lifshitz-Slyozov model*, `arXiv:2612.08896` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#25417 — `contributions/2026-12-10_lifshitz_slyozov_irreversible/NOTE.md`](../contributions/2026-12-10_lifshitz_slyozov_irreversible/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28193` | **Verifier SHA-256:** `3e314fa2c4fb968912dd4f7f2aa34bb6dc84758dbf5aff4601d7d9beb5c43af5`
- **Verification:** **CLEAN PASS** — `python -W error verify_lifshitz_slyozov_irreversible.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LifshitzSlyozovIrreversible.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q coagulation-fragmentation suites confirming probability/total-mass conservation, strict Lyapunov relaxation decay, and W_1 distance contraction toward x_inf
- Formalized 20 Init-only Lean 4.36.0 theorems including lyapunov_half_dissipation, mass_balance_monomer_cluster, and implicit_step_relaxation_sq (ALL_ZERO_BAD)
