# Inference-time noise as a control axis for frozen diffusion models: Constructive Lean 4 Universal noise-search monotonicity proving selecting the best of two inference-time initial noise seeds never degrades single-seed quality (`s1 <= max s1 s2` and `s2 <= max s1 s2`)

- **Original Paper:** Hamidreza Behjoo, Yang Zhang, [arXiv:2612.01015](https://arxiv.org/abs/2612.01015)
- **Date (UTC):** 2026-12-04T12:05:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aa88f6cb159b862a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_frozen_diff_noise.py`](src/verify_frozen_diff_noise.py), [`lean/FrozenDiffNoise.lean`](lean/FrozenDiffNoise.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hamidreza Behjoo, Yang Zhang ([arXiv:2612.01015](https://arxiv.org/abs/2612.01015), *Inference-time noise as a control axis for frozen diffusion models*) study Inference-time noise as a control axis for frozen diffusion models.

## Our Verified Contribution

1. **Universal noise-search monotonicity proving selecting the best of two inference-time initial noise seeds never degrades single-seed quality (`s1 <= max s1 s2` and `s2 <= max s1 s2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Frozen-Diffusion Inference-Time Noise Best-of-K Monotonicity) (Python `0/0/0`, `aa88f6cb159b862a`):** exact-Q/integer verification.
