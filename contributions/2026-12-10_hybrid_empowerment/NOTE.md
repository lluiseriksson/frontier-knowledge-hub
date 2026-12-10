# Empowerment in Hybrid Dynamical Systems (`arXiv:2612.09137`)

- **Cycle:** `#3061` | **Contrib:** `#24576` | **Sweep:** `#27297`
- **Opportunity ID:** `OPP-2026-12-10-27202`
- **Domain:** `Robotics & Control Theory (cs.RO; eess.SY)`
- **Python Verifier (`-W error`):** [`verify_hybrid_empowerment.py`](./verify_hybrid_empowerment.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3059ca6820928e8875c6b0621a6705843f12242d530b616f9133f01bbf7b40d5`
- **Lean 4.36.0 Module:** [`HybridEmpowerment.lean`](./HybridEmpowerment.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies backward LTV control sensitivity product eq:sensitivity, saltation-corrected hybrid transition composition lem:k-transitions, and waterfilling KKT optimality eq:waterfilling.

- Verified 3 exact-Q control-sensitivity and waterfilling suites confirming finite-difference LTV propagation, saltation matrix determinant multiplicativity, and equal marginal gain 1/nu
- Formalized 20 Init-only Lean 4.36.0 theorems including ltv_two_step_prop, waterfilling_total_power_balance, and hybrid_k_transitions_ordered (ALL_ZERO_BAD)
