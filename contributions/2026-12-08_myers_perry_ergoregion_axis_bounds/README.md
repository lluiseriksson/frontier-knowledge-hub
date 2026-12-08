# Cycle #2136 — 5D Myers-Perry Binary Ergoregion Axis & Convex Vertex Identities (`arXiv:2612.11449`)

- **Paper:** Enrique Mier-Alonso, María J. Rodríguez, Samuel Rosende Herrero, *Ergoregion Mergers in a New Light: Five-Dimensional Myers-Perry Binaries*, [`arXiv:2612.11449`](https://arxiv.org/abs/2612.11449) (`gr-qc`, `hep-th`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_myers_perry_ergoregion_axis_bounds.py`](./verify_myers_perry_ergoregion_axis_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/MyersPerryErgoregionAxisBounds.lean`](./lean/MyersPerryErgoregionAxisBounds.lean)

## Verified Core Results
1. **Ergoregion Midpoint vs Axis Inequality (`B.tex`):** Exact rational verification of $d_{\mathrm{mid}} = 1 + \frac{\alpha^2 + \beta^2}{2} = d_{\mathrm{ax}} + \frac{(\alpha - \beta)^2}{2} \ge d_{\mathrm{ax}} = 1 + \alpha\beta$, with strict equality iff $\alpha = \beta$.
2. **Vertex Weight Simplex & Spin Admissibility (`app:eq_A_conditions`, `app:eq_pure_N_vertices`):** Exact checks on $A > 0$, $A + |B| < 1$, $0 < A - B = 2 j_1 < 1$, and exact convex decomposition $A + \frac{1 - A + B}{2} + \frac{1 - A - B}{2} = 1$.
