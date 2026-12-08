# Cycle #2144 — Code2LiveDeck Presentation Sampling Weight Conservation (`arXiv:2612.11425`)

- **Paper:** Ruize Ma et al., *Code2LiveDeck: Agentic Generation of Dynamic Presentations*, [`arXiv:2612.11425`](https://arxiv.org/abs/2612.11425) (`cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_code2livedeck_partition_weights.py`](./verify_code2livedeck_partition_weights.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/Code2LiveDeckPartitionWeights.lean`](./lean/Code2LiveDeckPartitionWeights.lean)

## Verified Core Results
1. **Stratified Slide/Code Weight Conservation (`supplement.tex`):** Exact rational checks on uniform element-level weights $w_{k,u}^H = \frac{1}{N_H |M_k^H|}$ summing to $1$ across $N_H$ horizons, and branch weights allocating $0.50$ to $C_k$ and $0.75$ across stratified element groups $E_{k,j}$.
2. **Nonnegative Per-Group Normalized Stratum Density:** Exact rational verification of unit normalization $\sum_{j} \frac{s_j}{\sum_i s_i} \sum_{u \in E_{k,j}} \frac{1}{|E_{k,j}|} = 1$ cleanly in $\mathbb{Q}$.
