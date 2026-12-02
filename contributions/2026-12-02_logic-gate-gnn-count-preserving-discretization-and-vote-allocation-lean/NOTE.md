# Logic Gate GNNs with Exact Count-Preserving Rules: Constructive Lean 4 Discretization (eq:count), Greedy Vote-Allocation Completeness & End-to-End Audit

- **Original Paper:** Dehn Xu, Tim Katzke & Emmanuel Müller, [arXiv:2612.02147](https://arxiv.org/abs/2612.02147)
- **Date (UTC):** 2026-12-02T22:32:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8c51766fcd5e749d`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_logic_gate_gnn_rules.py`](src/verify_logic_gate_gnn_rules.py), [`lean/LogicGateGNNRules.lean`](lean/LogicGateGNNRules.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dehn Xu, Tim Katzke, and Emmanuel Müller ([arXiv:2612.02147](https://arxiv.org/abs/2612.02147), *Logic Gate Graph Neural Networks with Exact Count-Preserving Rules*) derive Equation `eq:count` converting rational neighbor-averaged GNN thresholds `sum_{u in N_cl} h_{u,j} > tau` into exact integer gate-vote counts `sum_g N_g(v) >= floor(k*tau) + 1`, equivalent to existential integer vote allocations `(n_g)`.

## Our Verified Contribution

1. **Exact Rational-Threshold Discretization & Constructive Vote-Allocation Completeness (Lean 4):** Proves `k * num < V * den <=> ediv(k*num, den) + 1 <= V` over `Int` for ALL `V, num : Int`, `k, den > 0`, proves BOTH soundness (`allLe alloc Ns => sum alloc <= sum Ns`) AND constructive completeness via our executable `greedyAlloc T Ns` (`T <= sum Ns => allLe (greedyAlloc T Ns) Ns ∧ sum = T`), proves complement-sum duality `countTrue + countFalse = length`, and certifies Figure 1's `k_1 = 4, 1.25 -> 5` quarter-grid rule & `2^{2^D}` truth-table bounds with zero axioms.
2. **1,620-Triple Discretization & End-to-End 6-Node Logic-GNN Audit (Python `0/0/0`):** Verifies exact discretization across `1,620` `(k, p/q, V)` triples and verifies 100% prediction equivalence between continuous `Fraction` GNN aggregation and extracted count-preserving vote-allocation rules on both positive and complement channels across all `6` nodes (`24` threshold checks).
