# Countable Conflict Hypergraphs Characterize Hidden-Seed Randomized Multiclass Robustness (`arXiv:2612.11274`)

- **Cycle:** `#1877` | **Contrib:** `#18388` | **Domain:** `cs.LG` (Adversarial Robustness & Learning Theory)
- **Paper:** *Countable Conflict Hypergraphs Characterize Hidden-Seed Randomized Multiclass Robustness*, `arXiv:2612.11274`
- **Python Verifier:** [`verify_conflict_hypergraph_multiclass_robustness.py`](./verify_conflict_hypergraph_multiclass_robustness.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/ConflictHypergraphMulticlassRobustness.lean`](./lean/ConflictHypergraphMulticlassRobustness.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Packing Characterization of Robust Accuracies (`Thm. packing`):** Optimal deterministic robust accuracy equals weighted independence/packing number $A^*_{\mathrm{Det}} = \alpha_p(H)$ ($R^*_{\mathrm{Det}} = 1 - \alpha_p(H)$) while optimal randomized hidden-seed robust accuracy equals fractional packing optimum $A^*_{\mathrm{Ran}} = \alpha_p^*(H)$ ($R^*_{\mathrm{Ran}} = 1 - \alpha_p^*(H)$).
2. **Exact Randomized Gain Integrality Gap (`Cor. gap`):** Randomization gain is exactly the hypergraph packing--fractional gap $\mathrm{RG}(\mathbb{P}; \mathcal{B}) = \alpha_p^*(H) - \alpha_p(H) \ge 0$, vanishing iff the conflict hypergraph LP relaxation is integral ($1$ vs $3/2$ gap $= 1/2$ on odd triangle/3-cycle graphs; $1/10$ non-separated gap witness).
3. **Maximal-Edge Sufficiency (`Prop. maximal`):** Pairwise/minimal fractional packing constraints follow identically from maximal edges $e \in E_{\max}(H)$ restricted via nonempty intersections $e \cap F$ on finite sub-hypergraphs $F \subseteq V$.
