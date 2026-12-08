# Cycle #2072 — Short-Hops JEPA Planning Union Bound & Discrete Gronwall Error Envelope (`arXiv:2612.11606`)

- **Paper:** Tal Oved, Lior Wolf, *Short Hops, Long Plans: Training-Free Long-Horizon Planning with JEPA World Models*, [`arXiv:2612.11606`](https://arxiv.org/abs/2612.11606) (`cs.RO`, `cs.AI`, `cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_short_hops_jepa_gronwall_union.py`](./verify_short_hops_jepa_gronwall_union.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ShortHopsJepaGronwallUnion.lean`](./lean/ShortHopsJepaGronwallUnion.lean)

## Verified Core Results
1. **Closed-Loop Hop Success Bernoulli Inequality (`thm:hops`):** Exact rational verification that `(1 - delta)^N >= 1 - N*delta` for all `delta in [0, 1]` and hop counts `N >= 1`.
2. **Discrete Gronwall Error Trajectory (`eq:gronwall`) & Goal Distance Cost (`eq:cost`):** Exact check that `e_{k+1} = L e_k + w` matches closed-form `L^k e_0 + w (L^k - 1)/(L - 1)` for `L != 1` and `e_0 + k w` at `L = 1`.
