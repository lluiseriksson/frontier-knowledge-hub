# Q-Map Fusion: Recovering Shared World Models from Frozen Value Functions: Constructive Lean 4 Universal Bellman-inversion criterion proving the exact one-step residual `Q - (r + g * V)` vanishes on `Int` IFF the frozen value function satisfies exact Bellman consistency `Q = r + g * V`

- **Original Paper:** Fangzhou Lin, Shuo Xing, Xin Li, Wenbin He, Zhengzhong Tu, Liu Ren, [arXiv:2612.02901](https://arxiv.org/abs/2612.02901)
- **Date (UTC):** 2026-12-04T04:51:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9fd9d1052924cce3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qmap_fusion_rl.py`](src/verify_qmap_fusion_rl.py), [`lean/QmapFusionRl.lean`](lean/QmapFusionRl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fangzhou Lin, Shuo Xing, Xin Li, Wenbin He, Zhengzhong Tu, Liu Ren ([arXiv:2612.02901](https://arxiv.org/abs/2612.02901), *Q-Map Fusion: Recovering Shared World Models from Frozen Value Functions*) study Q-Map Fusion: Recovering Shared World Models from Frozen Value Functions.

## Our Verified Contribution

1. **Universal Bellman-inversion criterion proving the exact one-step residual `Q - (r + g * V)` vanishes on `Int` IFF the frozen value function satisfies exact Bellman consistency `Q = r + g * V` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Q-Map Fusion Exact Bellman-Inversion Zero-Residual Equivalence) (Python `0/0/0`, `9fd9d1052924cce3`):** exact-Q/integer verification.
