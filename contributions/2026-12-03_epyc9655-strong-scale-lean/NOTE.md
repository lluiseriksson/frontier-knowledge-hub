# Rank Count, Placement and Decomposition: Strong Scaling of an Automotive RANS Case on the AMD EPYC 9655 Nodes of HoreKa 2: Constructive Lean 4 Universal Amdahl Strong-Scaling Speedup Ceilings (S(P) < 1/s & S(P) < P) + 8x24 NUMA Geometry

- **Original Paper:** Gregor Olenik, [arXiv:2612.03357](https://arxiv.org/abs/2612.03357)
- **Date (UTC):** 2026-12-03T17:03:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1f5e177c7f0709db`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_epyc9655_strong_scale.py`](src/verify_epyc9655_strong_scale.py), [`lean/Epyc9655StrongScale.lean`](lean/Epyc9655StrongScale.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gregor Olenik ([arXiv:2612.03357](https://arxiv.org/abs/2612.03357), *Rank Count, Placement and Decomposition: Strong Scaling of an Automotive RANS Case on the AMD EPYC 9655 Nodes of HoreKa 2*) measure strong scaling and NUMA-aware MPI rank placement for automotive RANS CFD on dual-socket 192-core AMD EPYC 9655 nodes.

## Our Verified Contribution

1. **Universal Amdahl Strong-Scaling Speedup Ceilings (S(P) < 1/s & S(P) < P) + 8x24 NUMA Geometry (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Amdahl Ceiling, Efficiency Decay & 192-Core NUMA Audit (Python `0/0/0`, `1f5e177c7f0709db`):** exact-Q/integer verification.
