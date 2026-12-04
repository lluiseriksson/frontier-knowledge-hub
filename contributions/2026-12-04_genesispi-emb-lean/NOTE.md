# GenesisPi: Bidirectional Attention and Multi-Teacher Distillation for Embodied Spatial Reasoning: Constructive Lean 4 Universal 3-Teacher Distillation Envelope proving weighted teacher targets `w1 * t1 + w2 * t2 + w3 * t3` are bounded above by `(w1 + w2 + w3) * max t1 (max t2 t3)` and below by `(w1 + w2 + w3) * min t1 (min t2 t3)`

- **Original Paper:** Fan Yang, Yipu Wang, Han Wang, Shurong Zheng, Zhaowen Li, Yidong Ma, Jiang Shao, Hao Wu, Chaoyang Zhao, Ming Tang, Feng-Long Xie, Xu Tang, Feilong Chen, Xiaolong Zheng, Jinqiao Wang, [arXiv:2612.05871](https://arxiv.org/abs/2612.05871)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ffd7ab2f5396e6de`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_genesispi_emb.py`](src/verify_genesispi_emb.py), [`lean/GenesispiEmb.lean`](lean/GenesispiEmb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fan Yang, Yipu Wang, Han Wang, Shurong Zheng, Zhaowen Li, Yidong Ma, Jiang Shao, Hao Wu, Chaoyang Zhao, Ming Tang, Feng-Long Xie, Xu Tang, Feilong Chen, Xiaolong Zheng, Jinqiao Wang ([arXiv:2612.05871](https://arxiv.org/abs/2612.05871), *GenesisPi: Bidirectional Attention and Multi-Teacher Distillation for Embodied Spatial Reasoning*) study GenesisPi: Bidirectional Attention and Multi-Teacher Distillation for Embodied Spatial Reasoning.

## Our Verified Contribution

1. **Universal 3-Teacher Distillation Envelope proving weighted teacher targets `w1 * t1 + w2 * t2 + w3 * t3` are bounded above by `(w1 + w2 + w3) * max t1 (max t2 t3)` and below by `(w1 + w2 + w3) * min t1 (min t2 t3)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GenesisPi Multi-Teacher Spatial Distillation Convex Envelope) (Python `0/0/0`, `ffd7ab2f5396e6de`):** exact-Q/integer verification.
