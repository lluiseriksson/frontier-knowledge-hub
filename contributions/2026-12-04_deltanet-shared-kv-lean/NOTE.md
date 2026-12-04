# Compressing Gated DeltaNet States with a Shared Value Basis and an Adaptive Residual: Constructive Lean 4 Universal recurrent-state compression bound proving shared-basis rank strictly below full per-head value dimension (`rShr < dFull`) strictly lowers total state footprint across `1 <= H` attention heads (`H * rShr < H * dFull`)

- **Original Paper:** Ivan Krivorotov, Egor Maximov, Aleksei Merkelov, Vasiliy Alekseev, Valentin Beliaev, Nikita Arsenin, [arXiv:2612.02307](https://arxiv.org/abs/2612.02307)
- **Date (UTC):** 2026-12-04T09:44:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9a2dfbff207cc5d5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_deltanet_shared_kv.py`](src/verify_deltanet_shared_kv.py), [`lean/DeltanetSharedKv.lean`](lean/DeltanetSharedKv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ivan Krivorotov, Egor Maximov, Aleksei Merkelov, Vasiliy Alekseev, Valentin Beliaev, Nikita Arsenin ([arXiv:2612.02307](https://arxiv.org/abs/2612.02307), *Compressing Gated DeltaNet States with a Shared Value Basis and an Adaptive Residual*) study Compressing Gated DeltaNet States with a Shared Value Basis and an Adaptive Residual.

## Our Verified Contribution

1. **Universal recurrent-state compression bound proving shared-basis rank strictly below full per-head value dimension (`rShr < dFull`) strictly lowers total state footprint across `1 <= H` attention heads (`H * rShr < H * dFull`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gated-DeltaNet Shared-Value-Basis State-Compression Dominance) (Python `0/0/0`, `9a2dfbff207cc5d5`):** exact-Q/integer verification.
