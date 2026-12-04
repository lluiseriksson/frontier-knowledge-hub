# AutoCache: Agent-Designed Caching for Image and Video Generation: Constructive Lean 4 Universal diffusion-caching speedup identity proving reusing cached activations on `k <= T` denoising steps of backbone cost `C` reduces total cost from `T * C` to `(T - k) * C` with exact savings `k * C`

- **Original Paper:** Canyu Shen, Yang Chen, Gezhi Zhu, Xuemei Zhou, Teng Long, Vincent Tao Hu, [arXiv:2612.03856](https://arxiv.org/abs/2612.03856)
- **Date (UTC):** 2026-12-04T04:50:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a4913b0936618d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_autocache_diff_reu.py`](src/verify_autocache_diff_reu.py), [`lean/AutocacheDiffReu.lean`](lean/AutocacheDiffReu.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Canyu Shen, Yang Chen, Gezhi Zhu, Xuemei Zhou, Teng Long, Vincent Tao Hu ([arXiv:2612.03856](https://arxiv.org/abs/2612.03856), *AutoCache: Agent-Designed Caching for Image and Video Generation*) study AutoCache: Agent-Designed Caching for Image and Video Generation.

## Our Verified Contribution

1. **Universal diffusion-caching speedup identity proving reusing cached activations on `k <= T` denoising steps of backbone cost `C` reduces total cost from `T * C` to `(T - k) * C` with exact savings `k * C` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AutoCache Agent-Designed Diffusion Backbone-Reuse Compute Savings) (Python `0/0/0`, `5a4913b0936618d2`):** exact-Q/integer verification.
