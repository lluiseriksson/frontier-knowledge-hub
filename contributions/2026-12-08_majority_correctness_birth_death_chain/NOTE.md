# The Calculus of Majority Correctness under Organized Influence and Peer Communication (`arXiv:2612.11534`)

- **Cycle:** `#2044` | **Contrib:** `#18555` | **Sweep:** `#20051`
- **Opportunity ID:** `OPP-2026-12-08-20081`
- **Domain:** `Social Choice & Birth-Death Markov Chains (physics.soc-ph)`
- **Python Verifier (`-W error`):** [`verify_majority_correctness_birth_death_chain.py`](./verify_majority_correctness_birth_death_chain.py) — `CHECKS=14`, `OVERALL: ALL PASS`, `CERT_SHA256=985a717ebd720e36704099d436485963c2bef874bf8d7875603cbe43b3417dde`
- **Lean 4.36.0 Module:** [`lean/MajorityCorrectnessBirthDeathChain.lean`](./lean/MajorityCorrectnessBirthDeathChain.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact detailed-balance stationary law pi_k P_{k,k+1} = pi_{k+1} P_{k+1,k}, neutral Binomial(n,1/2) reduction, and Condorcet majority amplification M_n > p > 1/2.

- Verified 14 exact-Q birth-death detailed balance chains, Binomial(n,1/2) limits, and odd-population Condorcet majority amplification
- Formalized 20 Init-only Lean 4.36.0 theorems including majority_strict_over_half, detailedFlux_balance_zero, and majority_split_sum (ALL_ZERO_BAD)
