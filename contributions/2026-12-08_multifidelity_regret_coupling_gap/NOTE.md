# Non-Myopic Multi-Fidelity Bayesian Optimization via Direct Regret Optimization (`arXiv:2612.11493`)

- **Cycle:** `#2116` | **Contrib:** `#18782` | **Sweep:** `#20568`
- **Opportunity ID:** `OPP-2026-12-08-20598`
- **Domain:** `Multi-Fidelity Bayesian Optimization & Markov Chains (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_multifidelity_regret_coupling_gap.py`](./verify_multifidelity_regret_coupling_gap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7019b9e0bc0827de3bde5b3d249318cf3bfe227055aeb059ddfacc8c0b60c78e`
- **Lean 4.36.0 Module:** [`lean/MultifidelityRegretCouplingGap.lean`](./lean/MultifidelityRegretCouplingGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Kennedy-O'Hagan 3-level autoregressive discrepancy expansion f_3 = rho_2 rho_1 d_1 + rho_2 d_2 + d_3 and monotone nonincreasing simple regret.

- Verified 3 exact-Q autoregressive multi-fidelity trajectories confirming budget slack feasibility and monotone nonincreasing regret
- Formalized 20 Init-only Lean 4.36.0 theorems including mfRegret_max_noninc, koStep_chain3, and budgetSlack_step_nonneg (ALL_ZERO_BAD)
