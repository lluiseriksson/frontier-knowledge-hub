# Regularized Online Residual RL for High-Dimensional Action Chunks: Constructive Lean 4 Universal residual-action safety box proving clamping online residual delta within `[-eps, eps]` (`-eps <= d` and `d <= eps`) keeps the executed action `a + d` inside `[a - eps, a + eps]`

- **Original Paper:** Minsung Yoon, Yonghoon Dong, Seonil Son, Seongmin Lee, Jeongwon Pyo, Sung-Eui Yoon, [arXiv:2612.01035](https://arxiv.org/abs/2612.01035)
- **Date (UTC):** 2026-12-04T12:05:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5cdec4f8f1c0cb6c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_resrl_chunk_clamp.py`](src/verify_resrl_chunk_clamp.py), [`lean/ResrlChunkClamp.lean`](lean/ResrlChunkClamp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Minsung Yoon, Yonghoon Dong, Seonil Son, Seongmin Lee, Jeongwon Pyo, Sung-Eui Yoon ([arXiv:2612.01035](https://arxiv.org/abs/2612.01035), *Regularized Online Residual RL for High-Dimensional Action Chunks*) study Regularized Online Residual RL for High-Dimensional Action Chunks.

## Our Verified Contribution

1. **Universal residual-action safety box proving clamping online residual delta within `[-eps, eps]` (`-eps <= d` and `d <= eps`) keeps the executed action `a + d` inside `[a - eps, a + eps]` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Regularized Online Residual-RL Action-Chunk Trust-Region Envelope) (Python `0/0/0`, `5cdec4f8f1c0cb6c`):** exact-Q/integer verification.
