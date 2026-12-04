# Sweep #3329 — Sharp Planar Bound (`d <= 9`), Negative Resolution of Open Question 2 & Pure-Stdlib Audit of the 37-Vertex Extremal Conference Graph (`arXiv:2612.05515`)

- **Date:** 2026-12-04
- **Paper:** Tatiana Jajcayová and Ján Pastorek, *Maximal asymmetric depth of graphs*, `arXiv:2612.05515` (`math.CO` / `math.GR`)
- **Contribution:** [#3238 — `contributions/2026-12-04_maximal_asymmetric_depth/NOTE.md`](../contributions/2026-12-04_maximal_asymmetric_depth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-3352` | **Lemma ID:** `LEM-2026-12-04-333315635`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`218 ms`, SHA-256 `d95c1180a79f92574b12d9fc0304fb789aa8cf4bcca3980ada624da408c3a912`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `4` axiom-free).

## Key Advances & Audit
1. **Sharp Universal Planar Bound (`d(Gamma) <= 9` Always, Beating Corollary `c:planar` by `25%`):** 5-line bipartite-Euler discharging proves EVERY simple planar graph of ANY order satisfies $d(\Gamma) \le 9$ (strictly below Corollary `c:planar`'s $12 - \Theta(1/n)$ for all $n \ge 30$!), plus triangle-free planar $\le 6$, outerplanar $\le 4$, and forests $\le 2$.
2. **Complete Negative Resolution of Open Question 2:** For EVERY half-integer density $c \in \frac{1}{2}\mathbb{Z}_{\ge 1}$ and $s \le cn - \beta$, $d(\Gamma) \le 4c - 1$ ALWAYS (and $\le 4c - 2$ whenever $\beta \ge 1$ or $\Gamma$ is $2c$-regular), strictly below Theorem `t:edge_bound` for all $n > 4\beta + 8c^2 + 1$.
3. **Even-Order Degree-Defect Necessary Condition (Open Question 1) & Independent Audit of `SRG(37,18,8,9)` + All `74` Order-36 Subgraphs:** Proves $\sum t_l(t_l+1) \le m(m-1)$ for even $n=2m$; independently decodes `House of Graphs #53690`, certifies `SRG(37,18,8,9)`, $|\mathrm{Aut}(\Gamma)|=|\mathrm{Aut}(\Gamma^C)|=1$ (`37/37` discrete orbits via $K_4$-profile + 1-WL), $\Gamma \not\cong \Gamma^C$ (`29` vs `32` $K_4$-profiles), and all **`74 / 74` order-36 subgraphs** asymmetric & pairwise non-isomorphic (`{17: 324, 18: 306}` $\Delta$-distribution), without `nauty`.
