# Offloading Scientific Workflow Jobs Across Multi-Cluster Environments via Prediction-Based Makespan Simulation: Constructive Lean 4 Universal Two-Cluster Offload Makespan Bound proving splitting positive cluster workloads (`1 <= t1`, `1 <= t2`) strictly beats single-cluster execution `max t1 t2 < t1 + t2` with exact overlapped time `min t1 t2`

- **Original Paper:** Niklas Fomin, Jonathan Bader, Leon Uwe Schaeffer, Diellza Sherifi, Odej Kao, [arXiv:2612.05917](https://arxiv.org/abs/2612.05917)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`02646f299a1d2a69`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mclust_offload.py`](src/verify_mclust_offload.py), [`lean/MclustOffload.lean`](lean/MclustOffload.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Niklas Fomin, Jonathan Bader, Leon Uwe Schaeffer, Diellza Sherifi, Odej Kao ([arXiv:2612.05917](https://arxiv.org/abs/2612.05917), *Offloading Scientific Workflow Jobs Across Multi-Cluster Environments via Prediction-Based Makespan Simulation*) study Offloading Scientific Workflow Jobs Across Multi-Cluster Environments via Prediction-Based Makespan Simulation.

## Our Verified Contribution

1. **Universal Two-Cluster Offload Makespan Bound proving splitting positive cluster workloads (`1 <= t1`, `1 <= t2`) strictly beats single-cluster execution `max t1 t2 < t1 + t2` with exact overlapped time `min t1 t2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-Cluster Scientific-Workflow Offloading Makespan Speedup Identity) (Python `0/0/0`, `02646f299a1d2a69`):** exact-Q/integer verification.
