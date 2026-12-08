# Cycle #1998 — Weighted Union-Find Surface-Code Decoding & Event Jumps (`arXiv:2612.11609`)

- **Paper:** Heramb Kumar Karil, Selvagangai C., Foram P. Shingala, Natarajan Venkatachalam, *Improving Weighted Union-Find Decoding Toward MWPM for Near-Term Surface-Code Quantum Computing*, [`arXiv:2612.11609`](https://arxiv.org/abs/2612.11609) (`quant-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_weighted_union_find_surface_code.py`](./verify_weighted_union_find_surface_code.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/WeightedUnionFindSurfaceCode.lean`](./lean/WeightedUnionFindSurfaceCode.lean)

## Verified Core Results
1. **Log-Likelihood Edge Weights & Event-Driven Union-Find Jumps (`eq:log_likelihood_weight`, `eq:event_driven_jump`):** For physical error probability $p_e \in (0, 1/2)$, $w_e = \ln\bigl(\frac{1-p_e}{p_e}\bigr) > 0$, strictly decreasing in $p_e$, while dual-growth schedule $\Delta = \min_{e:\,a_e > 0} (w_e - g_e)/a_e \ge 0$ guarantees $g_e + \Delta a_e \le w_e$ for every active edge and saturates at least one bottleneck edge cleanly.
2. **Surface-Code 3D Syndrome Detector Graph Cardinality (`eq:total_detectors`):** Exact evaluation of $|V_{\mathrm{det}}| = \frac{1}{2}(d+1)(d^2-1)$ across odd code distances $d \in \{3, 5, 7, 9, 11, 13\}$ yields $\{16, 72, 192, 400, 720, 1176\}$, plus logical-error-rate relative improvement symmetries.
