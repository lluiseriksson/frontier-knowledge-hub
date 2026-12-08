# Cycle #2132 — CausalViT Pairwise Geometry Gap & Clamped Token Importance Drop (`arXiv:2612.11463`)

- **Paper:** Muxi Diao et al., *CausalViT: A Native Causal Vision Encoder at Million-Token Scale*, [`arXiv:2612.11463`](https://arxiv.org/abs/2612.11463) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_causalvit_pair_geometry_drop.py`](./verify_causalvit_pair_geometry_drop.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/CausalVitPairGeometryDrop.lean`](./lean/CausalVitPairGeometryDrop.lean)

## Verified Core Results
1. **Cross-Modal Pairwise Cosine Separation (`eq:pair_geometry`):** Exact rational checks on positive/negative mean similarities $\mu_+$, $\mu_-$ and separation margin $\Delta_{\mathrm{pair}} = \mu_+ - \mu_-$.
2. **Token Budget Sum & Clamped Deletion Drop (`eq:ps_selection`, `04_patchselector.tex`):** Exact conservation of class-conditional selected token counts $\sum_c K_c = K$ and nonnegative loss drop $d = \max(\widetilde{C}(\varnothing) - \widetilde{C}(M), 0) \ge 0$.
