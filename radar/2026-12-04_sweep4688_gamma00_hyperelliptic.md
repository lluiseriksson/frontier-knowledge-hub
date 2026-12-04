# Sweep #4688 — The $\Gamma_{00}$ Conjecture and Hyperelliptic Jacobians (`arXiv:2612.06158`, Cycle #314)

- **Date:** 2026-12-04
- **Authors & Paper:** Samuel Grushevsky & Anatoli Shatsila (Stony Brook / Jagiellonian Univ.), *The $\Gamma_{00}$ conjecture and hyperelliptic Jacobians*, `arXiv:2612.06158` (`math.AG`)
- **Contribution:** [#4586 — `contributions/2026-12-04_gamma00_hyperelliptic/NOTE.md`](../contributions/2026-12-04_gamma00_hyperelliptic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4711` | **Lemma ID:** `LEM-2026-12-04-333315674`
- **Verification:** Clean pass audit — pure-stdlib zero-float $\mathbb{Q}[i]$ Grassmann exterior-algebra & $\mathbb{Q}$-RREF verifier `OVERALL: ALL PASS` (`37 ms`, SHA-256 `b7b672e2630bf3ceb82aeaa0c02bbaa3b3502701ae64904d36d6b372796cdea8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Strong $\Gamma_{00}$ ($\dim V_{00} > 0$) via Schreieder Criterion (`Theorem 1`, `Lemma 4`, `T1`–`T12`):** Certified $2^g \ge 16$ second-order theta dimension, Seshadri constant gap $2g/(g+1) < 2$, Bertini general-line avoidance of codimension-$\ge 2$ positive-fiber loci on $\widetilde\gamma: X \to \mathbb{P}^{g-1}$, and isogeny contradiction ruling out quadric images $H_t$ to construct $\Theta = Z + C$.
2. **Cubic Incidence & Rank-$\le 2$ Surface Proof (`Proposition 6`, `Theorem 7`, `T13`–`T19`):** Full Grassmann $\Lambda^*(Y)$ expansion over $\mathbb{Q}[i]$ for $g \in \{4,5,6\}$ confirms $\int_Y c_3(E)\wedge\eta = -\frac{1}{2}(\int_A \alpha\wedge\overline{\alpha}\wedge\omega^{g-2})(\int_X f^*\alpha\wedge\overline{f^*\alpha}) \ne 0$, forcing $B_x$ fibers of dimension $g-3$ and $\operatorname{rank}(C_x) \le 2$.
3. **Smith–Varley Reducible Gauss Divisors (`Proposition 8`, `T7`, `T20`):** Verified $\Theta$ normality ($\dim\Sing\Theta \le g-3 \implies R_1 + S_2$) and exact rank-4 nonvanishing of $2\times 2$ minors $l_{11}l_{22} - l_{12}l_{21}$ in $\Sym^2 H^0(X, a^*\Theta)$.
