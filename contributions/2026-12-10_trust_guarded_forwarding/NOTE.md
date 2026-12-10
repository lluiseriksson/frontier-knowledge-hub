# Congestion-Aware and Trust-Guarded Forwarding for Smartphone Mesh Networks: Design and Field Evaluation (`arXiv:2612.09031`)

- **Cycle:** `#3107` | **Contrib:** `#24997` | **Sweep:** `#27788`
- **Opportunity ID:** `OPP-2026-12-10-27693`
- **Domain:** `Networking and Internet Architecture (cs.NI)`
- **Python Verifier (`-W error`):** [`verify_trust_guarded_forwarding.py`](./verify_trust_guarded_forwarding.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ed8a2db4eff927f6513c95fafe83da52c17540ad34db98bf62ca95a002b7c7f1`
- **Lean 4.36.0 Module:** [`TrustGuardedForwarding.lean`](./TrustGuardedForwarding.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies guard-chain work eq:work adjacent-swap Smith-ratio identity thm:optimality, equal-probability cost tie-breaking, and amplification bound eq:amplification.

- Verified 3 exact-Q forwarding-chain suites confirming W' - W = P_{k-1}*(c_{k+1}*p_k - c_k*p_{k+1}) across all adjacent swaps, cost tie-breaking, and cluster budget amplification bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including adjacent_swap_work_diff, smith_ratio_optimality, and equal_prob_cost_tiebreaker (ALL_ZERO_BAD)
