# Cycle #2186 — FM-RAG Kish Effective Sample Size & Convex Label Fusion (`arXiv:2612.11304`)

- **Paper:** Zhenhao Chen, Shuo Yang, Dawei Li, Hao Xu, *FM-RAG Fusion: Globally Consistent Open-Vocabulary Hierarchical Spatial Memory for Online Robots*, [`arXiv:2612.11304`](https://arxiv.org/abs/2612.11304) (`cs.RO`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_fm_rag_effective_sample_bounds.py`](./verify_fm_rag_effective_sample_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/FmRagEffectiveSampleBounds.lean`](./lean/FmRagEffectiveSampleBounds.lean)

## Verified Core Results
1. **Kish Effective Cluster Sample Size (`eq:support`):** Exact rational checks verifying $1 \le N_{\mathrm{eff},c} = \frac{(\sum w_o)^2}{\sum w_o^2} \le M$ by Cauchy-Schwarz and uniformity equality $N_{\mathrm{eff},c} = M$ when all observation weights match.
2. **Open-Vocabulary Confidence Fusion (`eq:label`):** Exact checks on convex combination $z_{o\ell} = \alpha\frac{\mathbf{v}_o^{\mathsf{T}} \mathbf{t}_\ell + 1}{2} + (1 - \alpha) s_{o\ell} \in [0, 1]$ monotonicity and convex envelope guarantees.
