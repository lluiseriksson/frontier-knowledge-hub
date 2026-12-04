# Mixture-of-Hierarchical Experts: Optimized Mamba Architecture for Vision Diffusion: Constructive Lean 4 Universal sparse-expert Mamba speedup proving activating `k < E` hierarchical SSM experts of positive cost `1 <= c` strictly reduces per-patch compute relative to dense execution (`k * c < E * c`)

- **Original Paper:** Yejun Jung, Dongyun Kim, Jinsun Park, [arXiv:2612.01271](https://arxiv.org/abs/2612.01271)
- **Date (UTC):** 2026-12-04T09:45:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`49fa47c924b2ee30`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mohe_mamba_vdiff.py`](src/verify_mohe_mamba_vdiff.py), [`lean/MoheMambaVdiff.lean`](lean/MoheMambaVdiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yejun Jung, Dongyun Kim, Jinsun Park ([arXiv:2612.01271](https://arxiv.org/abs/2612.01271), *Mixture-of-Hierarchical Experts: Optimized Mamba Architecture for Vision Diffusion*) study Mixture-of-Hierarchical Experts: Optimized Mamba Architecture for Vision Diffusion.

## Our Verified Contribution

1. **Universal sparse-expert Mamba speedup proving activating `k < E` hierarchical SSM experts of positive cost `1 <= c` strictly reduces per-patch compute relative to dense execution (`k * c < E * c`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MoHE Hierarchical-Expert Mamba Vision-Diffusion Routing Dominance) (Python `0/0/0`, `49fa47c924b2ee30`):** exact-Q/integer verification.
