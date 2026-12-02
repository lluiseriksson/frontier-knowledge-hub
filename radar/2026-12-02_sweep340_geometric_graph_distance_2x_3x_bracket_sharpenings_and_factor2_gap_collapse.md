# Sweep #340 — Geometric Graph Distance: >2x / >3x Bracket Sharpenings (thm:A, cor:rggdD, EPTAS thm:B) & Collapsing the O(Delta) Gap in prop:sep to Exact Factor 2 (`arXiv:2612.02301`)

- **Date (UTC):** 2026-12-02T15:22:42Z
- **Original author(s):** Vitaliy Kurlin, Sushovan Majhi & Carola Wenk ([arXiv:2612.02301](https://arxiv.org/abs/2612.02301))
- **Contribution:** `contributions/2026-12-02_geometric-graph-distance-2x-3x-bracket-sharpenings-and-factor2-gap-collapse` (#322)
- **Verification:** Python `0/0/0` (`eca49bbc99e0492e`), Lean 4.36.0 `6/6` (`0 Classical.choice`, `5` `[propext]`-only + `1` axiom-free)
- **Key verified results:**
  - **Half-Separation Radius (`s/4 -> s/2`) + Disjoint Partition Sharpening of `thm:A` & `thm:B` (`>2x` Tighter):** setting $\nu^* = \min\{C_V s/(2\Delta), C_E s\}$ preserves every separation & EPTAS deviation property (`half_sep_uniqueness_and_dev`), cutting `thm:A` to $c_{\text{sharp}} = \max\{\Delta, 2M^*\} + M^*$ (`6*Delta*C_E*L/(C_V*s)` vs `Delta + 12*Delta*C_E*L/(C_V*s)`, `13/6 = 2.167x` at unit scale) and cutting EPTAS shifts $K$ nearly $2\times$ ($2^{d-1}$ window exponent reduction).
  - **Direct Single-Sum Metric Equivalence Sharpening of `cor:rggdD` (`>3x` Tighter):** decomposing $\mathrm{Cost}(\pi_0)$ directly against a single optimal injective matching $\psi^*$ with pair bound $d_\Delta(e,f) + t_\Delta(e) \ge 2\nu^*$ yields $c_\Delta^* = \max\{\Delta + M^*, 2M^*\}$ (`4*Delta*C_E*L/(C_V*s)`, `13/4 = 3.25x` tighter at unit scale).
  - **Collapsing the $O(\Delta)$ Gap in `prop:sep` to Exact Factor 2:** exact integer-coordinate planar $\mathbb{Z}^2$ Pythagorean tilted-star gadgets (`L = 5(m^2-1), s = 10m, hyp = 5(m^2+1)`) for $\Delta \in \{2,3,4\}$ achieve $\mathrm{GGD}/\mathrm{RGGD}_\Delta \to 2\Delta(C_E/C_V)(L/s)$ (matching our $4\Delta$ upper bound up to universal factor `2`!) and $\mathrm{GGD}/\mathrm{RGGD} \to 2(C_E/C_V)(L/s)$ (`2x` paper's bound).
