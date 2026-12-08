# ExactLLM: Exhaustively Evaluated Language-Model Games for Shapley & Interaction Estimators

- **arXiv ID:** `2612.11095` (`cs.LG`)
- **Author:** Oguzhan Katar
- **Paper:** *ExactLLM: Exhaustively Evaluated Language-Model Games for Benchmarking Shapley Value and Interaction Estimators*
- **Corpus Coordinates:** Batch 251 (`#1963`), `SW=19970`, `CN=18474`

## Summary of Verified Results

1. **Exact Möbius-Harsanyi Inversion, Shapley Value & SII Equivalence (`eq:value`, `eq:indices`, `eq:rse`):**
   Pure-`Fraction` exhaustive coalition checks across cooperative games ($n \in \{3,4,5\}$) prove exact Möbius recovery $v(S) = \sum_{T \subseteq S} m(T)$, exact identity between Harsanyi formula $\phi_i = \sum_{T \ni i} \frac{m(T)}{|T|}$ and permutation Shapley averages, efficiency $\sum_i \phi_i = v([n]) - v(\emptyset)$, exact agreement between $\phi_{ij}^{\mathrm{SII}} = \sum_{T \supseteq \{i,j\}} \frac{m(T)}{|T|-1}$ and discrete interaction derivatives, and relative squared error $\mathrm{RSE}(\hat\phi, \phi) \ge 0$.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/ExactLlmShapleyHarsanyiGames.lean` provides 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for two-player Harsanyi dividends, game log-odds differences, scaled efficiency identities, coalition subset weights, and RSE nonnegativity.

## Verification

- Python (`python -W error verify_exactllm_shapley_harsanyi_games.py`): zero-float exact rational cooperative game verification.
- Lean 4.36.0 (`lean/ExactLlmShapleyHarsanyiGames.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
