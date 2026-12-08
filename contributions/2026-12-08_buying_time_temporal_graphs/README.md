# Buying Time in Temporal Graphs (`arXiv:2612.11241`)

- **Cycle:** `#1883` | **Contrib:** `#18394` | **Domain:** `cs.CC` (Computational Complexity & Temporal Graph Algorithms)
- **Paper:** *Buying Time in Temporal Graphs*, `arXiv:2612.11241`
- **Python Verifier:** [`verify_buying_time_temporal_graphs.py`](./verify_buying_time_temporal_graphs.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/BuyingTimeTemporalGraphs.lean`](./lean/BuyingTimeTemporalGraphs.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Tight $W[2]$-Completeness & Set-Cover Equivalence (`Thm. connected-three`, `Thm. w2complete`):** For every fixed temporal lifetime $L \ge 3$ and $q \ge 1$, `WTA` and $q$-`WTA` are $W[2]$-complete parameterized by activation budget $B$ even when every snapshot is connected, via optimum-preserving reductions from `Set Cover` (inapproximable within $(1-\varepsilon) H_{|U|}$) and `RBSC` ($O(2^{(\log m)^{1-\varepsilon}})$ hardness).
2. **Tractable Greedy Harmonic Regimes (`Thm. fourapprox`):** Both $1$-`WTA` (unbounded lifetime) and `WTA` restricted to lifetime $L \le 4$ collapse to $H_n = \sum_{j=1}^n \frac{1}{j}$ polynomial-time greedy approximations matching the exact `Set Cover` lower bound up to $(1-\varepsilon)$.
3. **Harmonic Ratio & Subset Budget Identities:** Exact rational verification of harmonic numbers $H_n$ against dyadic lower/upper bounds, explicit temporal reachability coverage instances ($L=3$ vs $L=4$), and connected-snapshot temporal budget monotonicity.
