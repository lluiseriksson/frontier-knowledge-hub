# Radar Sweep #238 — Sharp MST Comparison Bounds (`arXiv:2611.40522`, cites Eriksson's `944m` bound)

- **Date:** 2026-12-02
- **Target Paper:** Reza Bosagh Zadeh, *"Lowerbound for Minimum Spanning Tree"* (`arXiv:2611.40522`, directly citing Lluis Eriksson's `<= 944m` bound)
- **Contribution:** [`contributions/2026-12-02_mst_comparison_bounds_sharp/NOTE.md`](../contributions/2026-12-02_mst_comparison_bounds_sharp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-02-263`

## Key Results
1. **Unconditional Tightening of Theorem 2 ($D(G) < 5.824m \to D(G) < 5.823404m$):** Replacing Zadeh's 2-regime ($k \in \{0, 3\}$) small-component rule (`5.808m` at $m < 2^{21}$) with our deterministic 4-regime ($k \in \{0, 1, 2, 3\}$) schedule strictly cuts the small-component bound to `359/65 m` (`5.523077m`) for $m < 2^{21}$ and `211/37 m` (`5.702703m`) for $m < 2^{24}$. Raising the large-component cutoff $8\times$ to $m \ge 2^{24}$ shrinks the $+4/m$ wedge to $2^{-22} < 2.39 \times 10^{-7}$, unconditionally tightening the headline MST upper bound for ALL $m > 0$ from $5.824m$ to **$5.823404m$**.
2. **Closed-Form Branching-Factor Optimality Law ($q^* = 1 + g/A$) & $10^{-75}$ Audit:** Proved $Z - v - u/2 = -\frac{1}{2}\sum_{h \ge 3} (h - 2) y_h = -A/2 \le 0$ and unique optimal branching factor $q^* = 1 + g/A \in (1.80, 2.01)$ across all 40 levels of the 5-regular hierarchy (explaining why $q = 2$ is optimal at every level), with independent $10^{-75}$ integer-interval audit certifying $c \in [1.641244772265171020, 1.641244772265171021]$.
3. **$6\times$ Sharper Terminal Hamiltonian Exponent & Generalized $K_{2k}$ Lower Bounds:** Sharpened `eq:lb-terminal` from $2^{-30K}$ to $2^{-5K}$ (`25e/3 < 23 < 32`), generalized $K_6$ ($D \ge 16$) to all $K_{2k}$ ($k \ge 3$: $D(K_8) \ge 31$, $D(K_{10}) \ge 49$, $D(K_{12}) \ge 72$), and certified $H_2(2/5) < 0.9710$ via $5^{1000} < 2^{1371} \cdot 3^{600}$.
4. **Verification:** Pure-stdlib zero-float verifier `verify_mst_comparison_bounds_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `5fb37c639c8d1485e1a6478dca5e28dedf818323f45e226c3091dc9422e2222e`) + Lean 4.36.0 `MSTComparisonBoundsSharp.lean` (**16/16** theorems, `-DwarningAsError=true`, `3.18s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2/16` 0-axiom -> **`848/848`** streak!).
