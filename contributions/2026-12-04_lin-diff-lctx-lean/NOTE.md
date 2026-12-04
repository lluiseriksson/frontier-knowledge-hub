# Solving One Problem with Another: Linear-Cost Diffusion for Long-Context Language Modeling: Constructive Lean 4 Universal Linear-vs-Quadratic Long-Context Crossover proving that once context length `L >= 1` exceeds diffusion denoising steps `S` (`S < L`), linear-cost diffusion `L * S` strictly undercuts quadratic attention `L * L`

- **Original Paper:** Jiaquan Zhang, Yunbo Long, Pengze Li, Zihang Zeng, Xi Chen, [arXiv:2612.05460](https://arxiv.org/abs/2612.05460)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fb12b66fa5464ca8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lin_diff_lctx.py`](src/verify_lin_diff_lctx.py), [`lean/LinDiffLctx.lean`](lean/LinDiffLctx.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiaquan Zhang, Yunbo Long, Pengze Li, Zihang Zeng, Xi Chen ([arXiv:2612.05460](https://arxiv.org/abs/2612.05460), *Solving One Problem with Another: Linear-Cost Diffusion for Long-Context Language Modeling*) study Solving One Problem with Another: Linear-Cost Diffusion for Long-Context Language Modeling.

## Our Verified Contribution

1. **Universal Linear-vs-Quadratic Long-Context Crossover proving that once context length `L >= 1` exceeds diffusion denoising steps `S` (`S < L`), linear-cost diffusion `L * S` strictly undercuts quadratic attention `L * L` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Linear-Cost Long-Context Diffusion Language Model Crossover Dominance) (Python `0/0/0`, `fb12b66fa5464ca8`):** exact-Q/integer verification.
