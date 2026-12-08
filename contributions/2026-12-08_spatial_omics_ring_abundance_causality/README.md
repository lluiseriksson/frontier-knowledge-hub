# Cycle #2075 — Spatial Omics Ring-Neighborhood Causal Contrast & Exclusion Buffer Bounds (`arXiv:2612.11625`)

- **Paper:** Amir Asiaee, Siyuan Ma, Hirak Sarkar, *Disentangling the causal roles of cell state and abundance in spatial omics*, [`arXiv:2612.11625`](https://arxiv.org/abs/2612.11625) (`cs.LG`, `q-bio.QM`, `stat.ME`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_spatial_omics_ring_abundance_causality.py`](./verify_spatial_omics_ring_abundance_causality.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SpatialOmicsRingAbundanceCausality.lean`](./lean/SpatialOmicsRingAbundanceCausality.lean)

## Verified Core Results
1. **Ring & Contact Cell-State Means (`sn-article.tex`):** Exact rational checks that `Z_bar^{ring}` lies inside `[min_{j in N_ring} Z_j, max_{j in N_ring} Z_j]`, zero-contact branch handles empty sets cleanly, and counterfactual shift `tau_state(0) = 0`.
2. **Spatial Cross-Validation Exclusion Buffer (`eq:buffer`):** Exact verification that pairwise distance separation `>= 2 r_out + r_buf` guarantees disjoint `r_out`-radius spatial rings between train and test folds via the triangle inequality.
