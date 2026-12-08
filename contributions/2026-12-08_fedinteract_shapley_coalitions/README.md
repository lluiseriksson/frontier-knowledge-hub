# FedInteract: Shapley Interactions Shape Learning Coalitions in Federated Learning

- **arXiv ID:** `2612.10914` (`cs.LG`)
- **Authors:** Manuel Röder, Frank-Michael Schleif
- **Paper:** *FedInteract: Shapley Interactions Shape Learning Coalitions in Federated Learning*
- **Corpus Coordinates:** Batch 250 (`#1957`), `SW=19964`, `CN=18468`

## Summary of Verified Results

1. **Exact Second-Order Discrete Derivative & Shapley Interaction Index (`eq:sii`, `eq:discrete_deriv`):**
   Pure-`Fraction` evaluation across coalitions $S \subseteq [N] \setminus \{i,j\}$ ($N \in \{2,\dots,7\}$) proves exact Grabisch/Fujimoto weight normalization $\sum_{S} m_2^{\mathrm{SII}}(|S|) = 1$, vanishing interactions under additive utilities, and exact recovery $I^{\mathrm{SII}}(\{i,j\}) = w_{ij}$ under pairwise quadratic synergies.
2. **Exact Coalition Parameter Aggregation & Symmetry (`eq:coalition_model`):**
   Verifies integer-weighted linear parameter updates $\theta_S = \theta^t + \frac{\sum_{i \in S} n_i \Delta_i^t}{\sum_{i \in S} n_i}$ and global-round client conservation (`eq:global_obj`).
3. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/FedInteractShapleyCoalitions.lean` provides 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for pairwise discrete derivative symmetry, additive annihilation, synergy invariance, coalition sample aggregation, and combinatorial denominator bounds.

## Verification

- Python (`python -W error verify_fedinteract_shapley_coalitions.py`): zero-float exact rational & combinatorial verification.
- Lean 4.36.0 (`lean/FedInteractShapleyCoalitions.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
