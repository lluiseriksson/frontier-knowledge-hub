# TriSpark: A Sparse Ternary Spiking Transformer with Event-Driven Acceleration on Edge FPGAs: Constructive Lean 4 Universal sparse-ternary modulation theorem (`Trit ∈ {neg, zero, pos}` mapped to `{-x, 0, +x}`)

- **Original Paper:** Jun Yang, Yingxuan Xiao, Feiyang Li, Tingyang Zou, Yumeng Cao, Changhong Li, [arXiv:2612.01314](https://arxiv.org/abs/2612.01314)
- **Date (UTC):** 2026-12-03T22:41:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cf196681e557e073`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_trispark_ternary.py`](src/verify_trispark_ternary.py), [`lean/TrisparkTernary.lean`](lean/TrisparkTernary.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jun Yang, Yingxuan Xiao, Feiyang Li, Tingyang Zou, Yumeng Cao, Changhong Li ([arXiv:2612.01314](https://arxiv.org/abs/2612.01314), *TriSpark: A Sparse Ternary Spiking Transformer with Event-Driven Acceleration on Edge FPGAs*) study TriSpark: A Sparse Ternary Spiking Transformer with Event-Driven Acceleration on Edge FPGAs.

## Our Verified Contribution

1. **Universal sparse-ternary modulation theorem (`Trit ∈ {neg, zero, pos}` mapped to `{-x, 0, +x}`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`TriSpark` Sparse Ternary Spiking Transformer: Multiplier-Free Energy-Cap Theorem) (Python `0/0/0`, `cf196681e557e073`):** exact-Q/integer verification.
