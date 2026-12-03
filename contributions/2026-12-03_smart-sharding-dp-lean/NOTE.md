# SMART-Sharding: Scaling Per-tensor Sharding Search with Symbolic Dynamic Programming: Constructive Lean 4 Universal Bellman DP Optimality Preservation & Zero-Axiom Static-Strategy Subsumption Proof

- **Original Paper:** Kimia Noorbakhsh, Samuel Kushnir, Kavya Sreedhar, Suvinay Subramanian, Mohammad Alizadeh, [arXiv:2612.02689](https://arxiv.org/abs/2612.02689)
- **Date (UTC):** 2026-12-03T17:03:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4396844844b8b585`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_smart_sharding_dp.py`](src/verify_smart_sharding_dp.py), [`lean/SmartShardingDp.lean`](lean/SmartShardingDp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kimia Noorbakhsh, Samuel Kushnir, Kavya Sreedhar, Suvinay Subramanian, Mohammad Alizadeh ([arXiv:2612.02689](https://arxiv.org/abs/2612.02689), *SMART-Sharding: Scaling Per-tensor Sharding Search with Symbolic Dynamic Programming*) search 2.1e34 per-tensor sharding plans via symbolic cost tables and memory-aware DP, achieving 1.22x-1.78x per-layer speedups over static FSDP/TP/EP.

## Our Verified Contribution

1. **Universal Bellman DP Optimality Preservation & Zero-Axiom Static-Strategy Subsumption Proof (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact 3-Layer Memory-Constrained DP vs Brute-Force Audit (Python `0/0/0`, `4396844844b8b585`):** exact-Q/integer verification.
