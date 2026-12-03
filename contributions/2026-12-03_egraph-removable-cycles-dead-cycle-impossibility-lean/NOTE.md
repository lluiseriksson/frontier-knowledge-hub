# Not All E-Graph Cycles Are Equal: Constructive Lean 4 Universal Local-Dead Cycle Impossibility Theorem, Realizability Monotonicity & Zero-Axiom [] Lossless Pruning Kernel

- **Original Paper:** Bin Sun, Jing Ye & Huawei Li, [arXiv:2612.04180](https://arxiv.org/abs/2612.04180)
- **Date (UTC):** 2026-12-03T07:03:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4738da303d28da3f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_egraph_removable_cycles.py`](src/verify_egraph_removable_cycles.py), [`lean/EGraphRemovableCycles.lean`](lean/EGraphRemovableCycles.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bin Sun, Jing Ye, and Huawei Li ([arXiv:2612.04180](https://arxiv.org/abs/2612.04180), *Not All E-Graph Cycles Are Equal: Identifying Removable Cycles for Extraction*) prove that e-graph cycles fall into distinct classes and that local-dead / unrealizable and non-optimal cycles can be pruned losslessly prior to acyclic extraction.

## Our Verified Contribution

1. **Universal Local-Dead Cycle Impossibility Theorem, Height Monotonicity & Zero-Axiom `[]` Lossless-Pruning Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) monotonicity of bottom-up height-`k` acyclic realizability `realAt nodes k c = true -> realAt nodes (k + 1) c = true`; (b) **Universal Local-Dead Cycle Impossibility Theorem**: if every e-node belonging to a class subset `S` depends on at least one child in `S`, then NO class in `S` is EVER realizable at ANY tree height `k : Nat` (by induction on `k`); and (c) **ZERO-AXIOM `[]`** exact realizability fixed-point kernel on a 5-class e-graph with both a live removable 3-cycle and a 2-class local-dead cycle.
2. **6-Topology Exhaustive Acyclic-DFS vs Bellman-DP Lossless Cycle-Pruning Audit (Python `0/0/0`):** Compares exhaustive acyclic tree extraction against bottom-up DP across 6 cyclic e-graph topologies, verifying lossless exact min-cost preservation after dead and non-improving cycle removal.
