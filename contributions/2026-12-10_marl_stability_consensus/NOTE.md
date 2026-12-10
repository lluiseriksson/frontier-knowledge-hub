# Stability-Guided Multi-Agent Deep Reinforcement Learning for Communication-Efficient and Safety-Constrained Consensus (`arXiv:2612.09235`)

- **Cycle:** `#3040` | **Contrib:** `#24555` | **Sweep:** `#27276`
- **Opportunity ID:** `OPP-2026-12-10-27181`
- **Domain:** `Multi-Agent Reinforcement Learning & Control (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_marl_stability.py`](./verify_marl_stability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0000915bba743dbd9dbcef2c1a614c1bc200434aaf532b18855ce585912f92bb`
- **Lean 4.36.0 Module:** [`MARLStabilityConsensus.lean`](./MARLStabilityConsensus.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies symmetric graph Laplacian adjacency eq:graph-symmetrization, Dirichlet quadratic identity x^T L x = sum A_{ij}(x_i - x_j)^2 >= 0, mean-preserving contractive consensus update, and Lyapunov cost sandwich eq:bound.

- Verified 3 exact-Q graph-Laplacian suites covering symmetrized adjacency, disagreement variance contraction, and consensus region diameters
- Formalized 20 Init-only Lean 4.36.0 theorems including laplacian_two_node_dirichlet, consensus_step_preserves_mean, and region_consensus_pair_diameter (ALL_ZERO_BAD)
