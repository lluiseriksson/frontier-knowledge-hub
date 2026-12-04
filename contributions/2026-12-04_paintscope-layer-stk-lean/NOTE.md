# Paintscope: Every Layer Holds a Picture: Constructive Lean 4 Universal layer-stack additivity proving decomposing a `L`-layer painting plus `dL` newly added semantic picture layers over canvas size `P` scales total layer pixels linearly (`(L + dL) * P = L * P + dL * P`)

- **Original Paper:** Gong Cheng, Minfeng Qi, ZhengHao Fang, Congcong Zhu, Tianqing Zhu, Wanlei Zhou, [arXiv:2612.01558](https://arxiv.org/abs/2612.01558)
- **Date (UTC):** 2026-12-04T09:45:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`45e66c19b657c229`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_paintscope_layer_stk.py`](src/verify_paintscope_layer_stk.py), [`lean/PaintscopeLayerStk.lean`](lean/PaintscopeLayerStk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gong Cheng, Minfeng Qi, ZhengHao Fang, Congcong Zhu, Tianqing Zhu, Wanlei Zhou ([arXiv:2612.01558](https://arxiv.org/abs/2612.01558), *Paintscope: Every Layer Holds a Picture*) study Paintscope: Every Layer Holds a Picture.

## Our Verified Contribution

1. **Universal layer-stack additivity proving decomposing a `L`-layer painting plus `dL` newly added semantic picture layers over canvas size `P` scales total layer pixels linearly (`(L + dL) * P = L * P + dL * P`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Paintscope Multi-Layer Canvas Stack Monotonicity) (Python `0/0/0`, `45e66c19b657c229`):** exact-Q/integer verification.
