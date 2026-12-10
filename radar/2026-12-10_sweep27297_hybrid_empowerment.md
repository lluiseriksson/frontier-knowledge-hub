# Sweep #27297 — Empowerment in Hybrid Dynamical Systems (`arXiv:2612.09137`, Cycle #3061)

- **Date:** 2026-12-10
- **Paper:** *Empowerment in Hybrid Dynamical Systems*, `arXiv:2612.09137` (`Robotics & Control Theory (cs.RO; eess.SY)`)
- **Contribution:** [#24576 — `contributions/2026-12-10_hybrid_empowerment/NOTE.md`](../contributions/2026-12-10_hybrid_empowerment/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27202` | **Verifier SHA-256:** `3059ca6820928e8875c6b0621a6705843f12242d530b616f9133f01bbf7b40d5`
- **Verification:** **CLEAN PASS** — `python -W error verify_hybrid_empowerment.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HybridEmpowerment.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q control-sensitivity and waterfilling suites confirming finite-difference LTV propagation, saltation matrix determinant multiplicativity, and equal marginal gain 1/nu
- Formalized 20 Init-only Lean 4.36.0 theorems including ltv_two_step_prop, waterfilling_total_power_balance, and hybrid_k_transitions_ordered (ALL_ZERO_BAD)
