# Sweep #22630 — How to Train Your Swarm: Counterfactual Credit for Scalable Communication (`arXiv:2612.10834`, Cycle #2398)

- **Date:** 2026-12-09
- **Paper:** *How to Train Your Swarm: Counterfactual Credit for Scalable Communication*, `arXiv:2612.10834` (`Multi-Agent Counterfactual Credit & Scalable Swarm Communication (cs.LG, cs.AI, cs.MA)`)
- **Contribution:** [#20524 — `contributions/2026-12-09_swarm_counterfactual_credit/NOTE.md`](../contributions/2026-12-09_swarm_counterfactual_credit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22220` | **Verifier SHA-256:** `b2292dcafa6e711ecf3e6c5c01bc2bfe3d046961a2cd1fcf8e7eee24bab230d9`
- **Verification:** **CLEAN PASS** — `python -W error verify_swarm_counterfactual_credit.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SwarmCounterfactualCredit.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q baseline policy-gradient invariance, LOO zero-sum conservation, and variance reduction checks
- Formalized 20 Init-only Lean 4.36.0 theorems including looAdv_eq_centered, looAdv_two_zero_sum, and centeredAdv_shift_invariant (ALL_ZERO_BAD)
