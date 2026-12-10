# Reputation with Frequent Actions (`arXiv:2612.09487`)

- **Cycle:** `#2932` | **Contrib:** `#24077` | **Sweep:** `#26723`
- **Opportunity ID:** `OPP-2026-12-10-26628`
- **Domain:** `Economic Theory & Dynamic Games (econ.TH)`
- **Python Verifier (`-W error`):** [`verify_reputation_frequent.py`](./verify_reputation_frequent.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3278a04fc2f3f4dfca11f2aa02efb8e2c7aa5012ed47e7b47511df44245d96d4`
- **Lean 4.36.0 Module:** [`ReputationFrequentActions.lean`](./ReputationFrequentActions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Bayesian log-odds updating gl_n and martingale invariance E[phi'] = phi, discounted average payoff normalization (1-delta) sum delta^k u_k, and action-frequency signal-to-noise scaling eq:signal and eq:brownian.

- Verified 3 exact-Q suites covering Bayes odds multiplication, posterior uncertainty decay, repeated deviation bounds, and m-subdivision SNR invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including bayes_total_prob_partition, discounted_norm_two_steps, and frequency_subdivision_var_invariant (ALL_ZERO_BAD)
