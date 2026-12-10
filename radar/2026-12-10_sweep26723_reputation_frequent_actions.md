# Sweep #26723 — Reputation with Frequent Actions (`arXiv:2612.09487`, Cycle #2932)

- **Date:** 2026-12-10
- **Paper:** *Reputation with Frequent Actions*, `arXiv:2612.09487` (`Economic Theory & Dynamic Games (econ.TH)`)
- **Contribution:** [#24077 — `contributions/2026-12-10_reputation_frequent_actions/NOTE.md`](../contributions/2026-12-10_reputation_frequent_actions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26628` | **Verifier SHA-256:** `3278a04fc2f3f4dfca11f2aa02efb8e2c7aa5012ed47e7b47511df44245d96d4`
- **Verification:** **CLEAN PASS** — `python -W error verify_reputation_frequent.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ReputationFrequentActions.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Bayes odds multiplication, posterior uncertainty decay, repeated deviation bounds, and m-subdivision SNR invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including bayes_total_prob_partition, discounted_norm_two_steps, and frequency_subdivision_var_invariant (ALL_ZERO_BAD)
