# Cycle #2002 — Efficient $1/4$-Competitive Prophet Inequality for Subadditive Allocations (`arXiv:2612.11643`)

- **Paper:** Twan Kroll, Calum MacRury, Rebecca Reiffenhäuser, *An Efficient 1/4-Competitive Prophet Inequality for Subadditive Combinatorial Allocations*, [`arXiv:2612.11643`](https://arxiv.org/abs/2612.11643) (`cs.DS`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_subadditive_prophet_quarter.py`](./verify_subadditive_prophet_quarter.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/SubadditiveProphetQuarter.lean`](./lean/SubadditiveProphetQuarter.lean)

## Verified Core Results
1. **Ex-Ante Subadditive Prophet Benchmarks & Euler-Series Inapproximability (`eq:welfare-upper-bound`, `eqn:ex-ante-intro`, `thm:negative-intro`):** Rational Padé bounds verify the gap between online threshold-priced welfare $1 - 2/e^2 + 1/e^3$, offline benchmark $1 - 3/e^2 + 2/e^3$, i.i.d. threshold ceiling $1/2$, and $1/4$-competitive subadditive online revenue-utility splitting.
2. **Threshold Telescoping & Subadditive Monotone Combinatorial Inequalities (`eq:three-quantities`, `lp:subadditive`):** Pointwise arrival decomposition $f_{ij}(h) - f_{(i+1)j}(h) = \alpha_{ij}(h)(q_{ij}(h)-q_{ij}(h+1)) + \alpha_{ij}(h+1)q_{ij}(h+1)$, subadditivity $v(A \cup B) \le v(A) + v(B)$, and revenue-plus-utility $\ge \tfrac{1}{4}\mathrm{OPT}_{\mathrm{LP}}$ charging.
