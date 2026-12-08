# Cycle #2084 — BrainGraphFormer Standardized Connectome Adjacency & Symmetry (`arXiv:2612.11648`)

- **Paper:** Amir Aghdam, Nikolaos Mouchtouris, Kevin Hines, Mahdi Alizadeh, *BrainGraphFormer: Anatomy-Aware Image-to-Graph Prediction of Brain Connectivity from T1-weighted MRI*, [`arXiv:2612.11648`](https://arxiv.org/abs/2612.11648) (`cs.CV`, `cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_braingraphformer_symmetric_adjacency.py`](./verify_braingraphformer_symmetric_adjacency.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/BraingraphformerSymmetricAdjacency.lean`](./lean/BraingraphformerSymmetricAdjacency.lean)

## Verified Core Results
1. **Standardized Brain Connectome Adjacency (`eq:edgeweight`, `eq:standardize`, `eq:graph`):** Exact rational checks on `g_{ij} = mu sum_{k in S_{ij}} w_k`, z-score normalization `(g_{ij} - g_bar_{ij}) / sigma_{ij}` (mean-centered sum `= 0`), symmetric adjacency `A_{ij} = A_{ji}`, zero diagonal `A_{ii} = 0`, and undirected edge count `E = N(N-1)/2`.
