# Sweep #197 — `arXiv:2611.41121` (Perfect Code Edge Repair: Open Problems 1, 3, and 4 Resolved)

- **Date:** 2026-12-02 | **Contribution:** #182 | **Opportunity:** `OPP-2026-12-02-221`
- **Paper:** Leonard M. Paleta, *Maximum Edge Repair Costs of Perfect Codes* (`arXiv:2611.41121`, `math.CO`)
- **Artifact:** [`contributions/2026-12-02_perfect_code_repair_sharp/NOTE.md`](../contributions/2026-12-02_perfect_code_repair_sharp/NOTE.md)

## Key Unconditional Breakthroughs
1. **Open Problem 1 (`prob:extremal`) completely solved for all $n \ge 2$:** Proved $r(\Gamma, C; e) \le \lceil(2n-1)/3\rceil = \lfloor(2n+1)/3\rfloor$ for EVERY finite simple graph (via auxiliary component-swap minimality), closing Paleta's linear gap $[\lceil(2n-1)/3\rceil, n-1]$ and sharpening Proposition `p:bounds` + Corollary `c:spread-order` ($\sigma_R \le \min\{\lfloor(2n+1)/3\rfloor - 2, 2\gamma - 1\}$).
2. **Open Problem 3 (`prob:spread`) resolved (unbounded linear spread):** Constructed connected fully edge-repairable family $\Gamma_{4,r}^{(5)}$ ($n = 4 + 5r$) with $R_{\min} = 2$, $R_{\max} = 2r + 2$, and $\sigma_R = 2r = 2\gamma - 2 = \frac{2}{5}(n - 4)$ (vs. Paleta's constant $\sigma_R = 2$).
3. **Open Problem 4 (`prob:regular`) resolved (sharp $d = 2$ vs. $d \ge 3$ threshold):** Constructed connected irreparable $d$-regular graphs admitting perfect codes for EVERY $d \ge 3$ ($n = 12$ for $d = 3$, $n = 15$ for $d = 4$, and universal $n = 2(d+1)$ family with $B(G_d) = \{uv, u'v'\}$ via triangle-freeness of $C_{d-1}$ for all $d \ge 5$).
4. **Verification:** Pure-stdlib zero-float verifier (`2,872` exhaustive invariant checks + witnesses, `OVERALL: ALL PASS`, SHA-256 `878c6361c39ee9e24e0c852dcc944137a5baf95f8235abd100acbdef8d5a18ac`) + zero-dependency Lean 4.36.0 formalization (`12/12` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).
