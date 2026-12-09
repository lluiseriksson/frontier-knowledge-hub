# How to Train Your Swarm: Counterfactual Credit for Scalable Communication (`arXiv:2612.10834`)

- **Cycle:** `#2398` | **Contrib:** `#20524` | **Sweep:** `#22630`
- **Opportunity ID:** `OPP-2026-12-09-22220`
- **Domain:** `Multi-Agent Counterfactual Credit & Scalable Swarm Communication (cs.LG, cs.AI, cs.MA)`
- **Python Verifier (`-W error`):** [`verify_swarm_counterfactual_credit.py`](./verify_swarm_counterfactual_credit.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b2292dcafa6e711ecf3e6c5c01bc2bfe3d046961a2cd1fcf8e7eee24bab230d9`
- **Lean 4.36.0 Module:** [`lean/SwarmCounterfactualCredit.lean`](./lean/SwarmCounterfactualCredit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies leave-one-out counterfactual advantage equivalence (N-1)*r_i - (sum_{j!=i} r_j) = N*r_i - sum_j r_j, zero-sum balance, and variance drop.

- Verified 3 exact-Q baseline policy-gradient invariance, LOO zero-sum conservation, and variance reduction checks
- Formalized 20 Init-only Lean 4.36.0 theorems including looAdv_eq_centered, looAdv_two_zero_sum, and centeredAdv_shift_invariant (ALL_ZERO_BAD)
