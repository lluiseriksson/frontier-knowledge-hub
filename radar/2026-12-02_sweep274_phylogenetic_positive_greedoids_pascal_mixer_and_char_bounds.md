# Sweep #274 — Positive Greedoids from Concave Phylogenetic Functions (`arXiv:2612.02365`)

- **Date (UTC):** 2026-12-02T08:20:39Z
- **Original authors:** Darij Grinberg & Benjamin Liber ([arXiv:2612.02365](https://arxiv.org/abs/2612.02365))
- **Contribution:** `contributions/2026-12-02_phylogenetic-positive-greedoids-pascal-mixer-1827x-char-bounds-and-ex12-obstruction` (#253)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: cd649114490655cd`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - **Constructive progress on Open Question 2 (lines 2287–2293):** drop-in strictly totally positive symmetric Pascal mixer $P_v = (\binom{i+j-2}{i-1}) = L_v L_v^T$ slashes max minors by `6x` ($m=4$), `49.2x` ($m=5$), and `1827.1x` ($m=6$: `2394` vs `4374000`) while yielding an explicit, $\phi$-independent prime characteristic bound $\mathcal{B}_{\mathrm{Pascal}}(T,X)$ (`220` vs `720` on Example 1.2; `6300` vs `222696`, a `35.3x` compression, on a 5-leaf ultrametric tree), verified via exact PLU over $\operatorname{Frac}(\mathbb{Q}[t^{\pm 1}])$ and exact $\mathbb{F}_p$ reduction ($\mathbb{F}_{223}, \mathbb{F}_{6301}$).
  - Universal Lean 4.36.0 division-free proof of Example 1.2's non-total-nonnegativity obstruction, Proposition 4.2's greedy-prefix optimality & telescoping, and Bhargava perimeter `eq:PER_tcpf` (also verified across all $2^5=32$ subsets).
