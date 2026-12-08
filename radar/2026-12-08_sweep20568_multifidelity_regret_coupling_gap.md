# Sweep #20568 — Non-Myopic Multi-Fidelity Bayesian Optimization via Direct Regret Optimization (`arXiv:2612.11493`, Cycle #2116)

- **Date:** 2026-12-08
- **Paper:** *Non-Myopic Multi-Fidelity Bayesian Optimization via Direct Regret Optimization*, `arXiv:2612.11493` (`Multi-Fidelity Bayesian Optimization & Markov Chains (cs.LG)`)
- **Contribution:** [#18782 — `contributions/2026-12-08_multifidelity_regret_coupling_gap/NOTE.md`](../contributions/2026-12-08_multifidelity_regret_coupling_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20598` | **Verifier SHA-256:** `7019b9e0bc0827de3bde5b3d249318cf3bfe227055aeb059ddfacc8c0b60c78e`
- **Verification:** **CLEAN PASS** — `python -W error verify_multifidelity_regret_coupling_gap.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MultifidelityRegretCouplingGap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q autoregressive multi-fidelity trajectories confirming budget slack feasibility and monotone nonincreasing regret
- Formalized 20 Init-only Lean 4.36.0 theorems including mfRegret_max_noninc, koStep_chain3, and budgetSlack_step_nonneg (ALL_ZERO_BAD)
