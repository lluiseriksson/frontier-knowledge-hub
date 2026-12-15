# Softmax Attention on Gaussian Mixtures: Linear When It Can, Selective When It Must: Constructive Lean 4 Statistical Risk-Variance Decomposition

- **Original Paper:** Simon Gabet, Etienne Boursier, Claire Boyer, [arXiv:2610.11798](https://arxiv.org/abs/2610.11798)
- **Date (UTC):** 2026-12-15T02:53:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0628e48ebc4e4df1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_softmax_attention_gaussian_11798.py`](src/verify_softmax_attention_gaussian_11798.py), [`lean/SoftmaxAttentionGaussian11798.lean`](lean/SoftmaxAttentionGaussian11798.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Simon Gabet, Etienne Boursier, Claire Boyer ([arXiv:2610.11798](https://arxiv.org/abs/2610.11798), *Softmax Attention on Gaussian Mixtures: Linear When It Can, Selective When It Must*) present results in stat.ML.

## Our Verified Contribution

1. **Universal Statistical Risk-Variance Decomposition (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `0628e48ebc4e4df1`):** exact rational/integer verification.
