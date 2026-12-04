# Sweep #4165 — Mixture-of-Hierarchical Experts: Optimized Mamba Architecture for Vision Diffusion: Constructive Lean 4 Universal sparse-expert Mamba speedup proving activating `k < E` hierarchical SSM experts of positive cost `1 <= c` strictly reduces per-patch compute relative to dense execution (`k * c < E * c`) (`arXiv:2612.01271`)

- **Date (UTC):** 2026-12-04T09:45:28Z
- **Original author(s):** Yejun Jung, Dongyun Kim, Jinsun Park ([arXiv:2612.01271](https://arxiv.org/abs/2612.01271))
- **Contribution:** `contributions/2026-12-04_mohe-mamba-vdiff-lean` (#4065)
- **Verification:** Python `0/0/0` (`49fa47c924b2ee30`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal sparse-expert Mamba speedup proving activating `k < E` hierarchical SSM experts of positive cost `1 <= c` strictly reduces per-patch compute relative to dense execution (`k * c < E * c`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MoHE Hierarchical-Expert Mamba Vision-Diffusion Routing Dominance) (`0/0/0`):** exact arithmetic audit (`49fa47c924b2ee30`).
