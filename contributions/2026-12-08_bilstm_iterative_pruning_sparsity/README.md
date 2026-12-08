# Cycle #2197 — BiLSTM Embedding Params & Iterative Pruning Density Law (`arXiv:2612.11281`)

- **Paper:** Dharmendra Singh Chaudhary et al., *Where the Weights Are: Embedding-Aware Pruning, Distillation, and Quantization of BiLSTM Sentiment Classifiers for CPU Deployment*, [`arXiv:2612.11281`](https://arxiv.org/abs/2612.11281) (`cs.LG`, `cs.CL`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_bilstm_iterative_pruning_sparsity.py`](./verify_bilstm_iterative_pruning_sparsity.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/BilstmIterativePruningSparsity.lean`](./lean/BilstmIterativePruningSparsity.lean)

## Verified Core Results
1. **Iterative Magnitude Pruning Sparsity telescoping (`eq:alpha`):** Exact rational checks on $\alpha_r = \frac{s_r - s_{r-1}}{1 - s_{r-1}}$ proving remaining density factorization $1 - s_r = (1 - \alpha_r)(1 - s_{r-1})$ and round-over-round product telescoping $1 - s_R = \prod_{r=1}^R (1 - \alpha_r)$.
2. **Embedding-Dominated Parameter Budget & Symmetric Int8 Clamp (`eq:params`, `eq:quant`):** Exact checks on $N(V) = 64 V + 174209$ positivity and quantized clamp range $[-127, 127]$.
