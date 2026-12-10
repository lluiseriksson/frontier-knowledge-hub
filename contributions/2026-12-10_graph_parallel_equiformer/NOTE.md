# Preserving Attention Normalization and Atomic Forces in Graph-Parallel Equiformer (`arXiv:2612.09504`)

- **Cycle:** `#2929` | **Contrib:** `#23694` | **Sweep:** `#26275`
- **Opportunity ID:** `OPP-2026-12-10-26180`
- **Domain:** `Distributed Computing & Geometric Equivariance (cs.DC; cs.GR)`
- **Python Verifier (`-W error`):** [`verify_graph_parallel_equiformer.py`](./verify_graph_parallel_equiformer.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=13fe486d0f55fef4448fa81067421481ae787ef58d0d8fcdd5405a762b32cf32`
- **Lean 4.36.0 Module:** [`GraphParallelEquiformer.lean`](./GraphParallelEquiformer.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies distributed edge attention recombination eq:attn, softmax shift invariance sum p_e(v_e - m_i) = 0, uneven DDP gradient scaling eq:method-ddp, assembly adjoint duality eq:app-assembly-adjoint, and exact Pythagorean SO(3) force equivariance.

- Verified 3 exact-Q suites covering 3-rank distributed attention, uneven-batch DDP invariance, and SO(3, Q) central force-work conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including softmax_shift_invariance_2_cleared, adjoint_bilinear_transpose_2x2, and rotation_345_force_work_invariance (ALL_ZERO_BAD)
