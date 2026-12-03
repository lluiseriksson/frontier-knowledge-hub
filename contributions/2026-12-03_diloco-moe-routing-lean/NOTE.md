# Distributed MoE Pretraining with DiLoCo: Routing Stability Under Infrequent Synchronization: Constructive Lean 4 Universal H-Step Communication Volume Reduction & Outer-Averaging Router Simplex Preservation

- **Original Paper:** Esther Xin, [arXiv:2612.01273](https://arxiv.org/abs/2612.01273)
- **Date (UTC):** 2026-12-03T17:03:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee01d34ee54f5f12`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_diloco_moe_routing.py`](src/verify_diloco_moe_routing.py), [`lean/DilocoMoeRouting.lean`](lean/DilocoMoeRouting.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Esther Xin ([arXiv:2612.01273](https://arxiv.org/abs/2612.01273), *Distributed MoE Pretraining with DiLoCo: Routing Stability Under Infrequent Synchronization*) analyze Mixture-of-Experts routing stability during low-communication DiLoCo distributed pretraining with infrequent synchronization.

## Our Verified Contribution

1. **Universal H-Step Communication Volume Reduction & Outer-Averaging Router Simplex Preservation (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q DiLoCo Sync-Cut & Router Probability-Simplex Audit (Python `0/0/0`, `ee01d34ee54f5f12`):** exact-Q/integer verification.
