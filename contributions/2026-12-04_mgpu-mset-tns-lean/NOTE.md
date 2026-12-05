# Scalable Multi-GPU Multiset Tensor Network State for Quantum Dynamics: Constructive Lean 4 Universal Multiset-TNS GPU Sharding proving sharding `k` electronic states per GPU across `1 <= g` GPUs with `1 <= k` handles `g * k` total states with `g ≤ g * k`, `k ≤ g * k`, and `1 ≤ g * k`.

- **Original Paper:** Jinjun Zeng, Zirui Sheng, Jianpeng Chen et al., [arXiv:2611.40851](https://arxiv.org/abs/2611.40851)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8a434fcbe54816ff`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mgpu_mset_tns.py`](src/verify_mgpu_mset_tns.py), [`lean/MgpuMsetTns.lean`](lean/MgpuMsetTns.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinjun Zeng, Zirui Sheng, Jianpeng Chen et al. ([arXiv:2611.40851](https://arxiv.org/abs/2611.40851), *Scalable Multi-GPU Multiset Tensor Network State for Quantum Dynamics*) study Scalable Multi-GPU Multiset Tensor Network State for Quantum Dynamics.

## Our Verified Contribution

1. **Universal Multiset-TNS GPU Sharding proving sharding `k` electronic states per GPU across `1 <= g` GPUs with `1 <= k` handles `g * k` total states with `g ≤ g * k`, `k ≤ g * k`, and `1 ≤ g * k`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-GPU Multiset Tensor-Network State Sharding Balance Identity) (Python `0/0/0`, `8a434fcbe54816ff`):** exact-Q/integer verification.
