# Effective Parallel Discrete Event Simulation on NUMA Machines through Ubiquitous Simulation-Object State: Constructive Lean 4 Universal Local-Replica Latency-Cut Identity & GVT Causality Lower-Bound Theorem

- **Original Paper:** Francesco Quaglia, [arXiv:2612.01528](https://arxiv.org/abs/2612.01528)
- **Date (UTC):** 2026-12-03T17:03:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e0f44f484be4dbbd`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_numa_pdes_state.py`](src/verify_numa_pdes_state.py), [`lean/NumaPdesState.lean`](lean/NumaPdesState.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Francesco Quaglia ([arXiv:2612.01528](https://arxiv.org/abs/2612.01528), *Effective Parallel Discrete Event Simulation on NUMA Machines through Ubiquitous Simulation-Object State*) eliminate remote NUMA memory stalls in parallel discrete event simulation via ubiquitous local simulation-object state.

## Our Verified Contribution

1. **Universal Local-Replica Latency-Cut Identity & GVT Causality Lower-Bound Theorem (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q NUMA Access-Latency Reduction & GVT Safety Audit (Python `0/0/0`, `e0f44f484be4dbbd`):** exact-Q/integer verification.
