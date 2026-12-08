# Sweep #18726 — Near-RT RIC MINLP Orthogonal RB Projection, Downlink SINR & Surrogate QoS Conservation (`arXiv:2612.09745`, Cycle #1609)

- **Date:** 2026-12-08
- **Paper:** *Resource Allocation in O-RAN Wireless Systems Using Multi-Agent Reinforcement Learning*, `arXiv:2612.09745` (`Wireless Communications, O-RAN Architecture & Multi-Agent RL (cs.NI, eess.SP)`)
- **Contribution:** [#17459 — `contributions/2026-12-08_oran_marl_resource_allocation/NOTE.md`](../contributions/2026-12-08_oran_marl_resource_allocation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18756` | **Lemma ID:** `LEM-2026-12-08-333316968`
- **Verification:** **CLEAN PASS** — python -W error verify_oran_marl_resource_allocation.py -> CHECKS=20/20, OVERALL: ALL PASS; lean -DwarningAsError=true OranMarlResourceAllocation.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `076afd9b5d12abdcb3c2f42b86ae6160fb7b3c17798d1b4044bb602b60fa8b6d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q verification that deterministic argmax RB assignment + normalized power masking maps continuous DRL actor outputs onto feasible MINLP constraints C1 (power) and C2 (orthogonal RB)
Exact multi-cell downlink SINR Eq. (8) evaluation proving identically zero intra-cell interference under orthogonal C2 allocation and strict SINR growth under desired-link power boosts
Exact QoS conservation law (K - violations)/K + violations/K == 1 in surrogate reward Eq. (11) and Near-RT RIC [10, 1000] ms vs sub-ms O-DU TTI timescale nesting
