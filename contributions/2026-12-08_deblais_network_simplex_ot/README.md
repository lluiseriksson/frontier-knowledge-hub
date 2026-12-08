# deblais: A Network Simplex for Exact Optimal Transport in Linear Memory

- **arXiv ID:** `2612.10976` (`math.OC`)
- **Author:** Jean-Baptiste Keck
- **Paper:** *deblais: A Network Simplex for Exact Optimal Transport in Linear Memory*
- **Corpus Coordinates:** Batch 250 (`#1959`), `SW=19966`, `CN=18470`

## Summary of Verified Results

1. **Exact Kantorovich Optimal Transport Strong Duality & Complementary Slackness (`eq:lp`):**
   Pure-`Fraction` network-simplex spanning-tree solver with tree potentials $(f_i, g_j)$ certifies exact primal-dual optimality $\sum_{i,j} P_{ij} c_{ij} = \sum_i a_i f_i + \sum_j b_j g_j$, dual feasibility $f_i + g_j \le c_{ij}$, and $P_{ij}(c_{ij} - f_i - g_j) = 0$ on discrete measures.
2. **Translation Centering & Box Reduced-Cost Pruning (`eq:center`, `eq:box`, `eq:lift`):**
   Exact algebraic checks prove invariance of optimal plans under translation $c_{ij} = \|x'_i - y'_j\|^2 + (2 x'_i \cdot \Delta + \|\Delta\|^2) - 2 y'_j \cdot \Delta$, box reduced-cost lower bounds $\min_{j \in B}(c_{ij} - f_i - g_j) \ge \mathrm{dist}(x_i, H_B)^2 - f_i - G_B$, and coarse-to-fine lifting marginal conservation.
3. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/DeblaisNetworkSimplexOt.lean` formalizes 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for weak duality, reduced-cost nonnegativity, affine cost shifting, centering distance algebra, and spanning-tree support counts.

## Verification

- Python (`python -W error verify_deblais_network_simplex_ot.py`): zero-float exact rational simplex & geometric OT verification.
- Lean 4.36.0 (`lean/DeblaisNetworkSimplexOt.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
