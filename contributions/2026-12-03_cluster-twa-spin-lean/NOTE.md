# Cluster truncated Wigner approximation for open quantum spin systems: Constructive Lean 4 Universal Inductive Cluster-TWA Linear vs Full-Liouville Exponential Scaling (15*M < 16^M - 1)

- **Original Paper:** Javad Vahedi, Martin Garttner, [arXiv:2612.02819](https://arxiv.org/abs/2612.02819)
- **Date (UTC):** 2026-12-03T21:00:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f016a7c3ef6815a5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cluster_twa_spin.py`](src/verify_cluster_twa_spin.py), [`lean/ClusterTwaSpin.lean`](lean/ClusterTwaSpin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Javad Vahedi, Martin Garttner ([arXiv:2612.02819](https://arxiv.org/abs/2612.02819), *Cluster truncated Wigner approximation for open quantum spin systems*) develop a dissipative cluster truncated Wigner approximation capturing intra-cluster quantum correlations in open Lindblad spin systems.

## Our Verified Contribution

1. **Universal Inductive Cluster-TWA Linear vs Full-Liouville Exponential Scaling (15*M < 16^M - 1) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer SU(2^c) Generator & Liouville Compression Audit (Python `0/0/0`, `f016a7c3ef6815a5`):** exact-Q/integer verification.
