# How Smooth Can Real-Time Action Chunking Be? Success--Smoothness Trade-offs of Inference-Time Guidance (`arXiv:2612.10747`)

- **Cycle:** `#2446` | **Contrib:** `#20572` | **Sweep:** `#22678`
- **Opportunity ID:** `OPP-2026-12-09-22268`
- **Domain:** `Real-Time Robotic Action Chunking Jerk Smoothness (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_action_chunk_discrete_jerk.py`](./verify_action_chunk_discrete_jerk.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0097d00721872726f43f411deb9a5a2b8ceb27352da48ccb0e87a418993ffb96`
- **Lean 4.36.0 Module:** [`lean/ActionChunkDiscreteJerk.lean`](./lean/ActionChunkDiscreteJerk.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies third-difference discrete jerk operator annihilation of all quadratic trajectories and constant 6*a3 cubic response.

- Verified 3 exact-Q quadratic trajectory jerk annihilation, cubic constant response 6*a3, and shift invariance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including jerk_quadratic_zero, jerk_cubic_term, and jerk_zero_pair_diff (ALL_ZERO_BAD)
