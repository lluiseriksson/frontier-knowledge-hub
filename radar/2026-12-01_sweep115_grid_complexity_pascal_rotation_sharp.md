# Radar Sweep #115 — Grid Complexity for Two-Dimensional Words (`arXiv:2611.38084`)

- **Date:** 2026-12-01
- **Source:** Cheng Zeng, Qingcheng Zeng, & Yumei Xue, *"Grid complexity for two-dimensional words"* (`arXiv:2611.38084`, `math.CO`)
- **Opportunity ID:** `OPP-2026-12-01-137`
- **Contribution #128:** [`contributions/2026-12-01_grid_complexity_pascal_rotation_sharp/NOTE.md`](../contributions/2026-12-01_grid_complexity_pascal_rotation_sharp/NOTE.md)
- **Target Repos:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/combinatorics-formal`

## Summary of Unconditional Contributions
1. **Sharp Incidence-Weight Refinement of Proposition 3 (`prop:differ`):** Proves $|\mathcal{F}_\beta(E) \setminus \mathcal{F}_\alpha(E)| \le \min(|D - E|, \lfloor (d|E| + (q-1)|E|p_\alpha(E))/2 \rfloor)$. For binary $d$-site perturbations of $0^{\mathbb{Z}^2}$, cuts Proposition 3's bound $d|E|$ asymptotically in half to $\lfloor (d+1)|E|/2 \rfloor$, attained sharply at $d = 1, 2, 3$ ($D=\{0,\lfloor N/2\rfloor\}$ and $D=\{0,1,N\}$ for $N \ge 3$).
2. **Full $p$-ary Grid Complexity of Modulo-$p$ Pascal Words for Every Prime $p \ge 2$:** Extends Section 6.2 (`p = 2`) to all primes $p \ge 2$ ($G_{P_p}(m,n) = p^{mn}$, $h_{\mathrm{grid}}(P_p) = \log p$) via horizontal translations alone, with both a primitive-root-free $K = p - 1$ base-$p^2$ construction (identical to the paper at $p=2$) and a compressed $K = \lfloor \log_2(p-2) \rfloor + 2$ primitive-root construction.
3. **Complete Classification of Mixed Rational/Irrational Rotation Words (Closing Section 5):** Proves exact circular-gap identity $2N - \max(c_0-1,0) - \max(c_1-1,0)$ and covering-space phase transition on $\mathbb{T}_{1/q}$ for $a \notin \mathbb{Q}, b = p/q$: generic $\lambda \notin \frac{1}{q}\mathbb{Z}$ transitions sharply at $m\min(\lambda, 1-\lambda) = 1/q$ between $2mr$ and $(2m-1)r + 1$; resonant $\lambda = c/q$ collapses to exact $G_\alpha(m,n) = mq$ ($n \ge q$).
4. **Explicit Non-Asymptotic DSS/KST Bound & Zarankiewicz Sharpness Audit:** Formalizes `eq:count`'s extension inequality $t \le (d-1) + \binom{t}{d}$, exact Pascal recurrence, explicit integer KST bound $(e - (r-1)k)^r \le (r-1)k^{2r-1}$, and proves `eq:count` strictly overshoots $z(q,q;2,2)$ for $q \ge 3$ ($7 > 6$ at $q=3$ certified exhaustively over all $512$ subgraphs of $K_{3,3}$ with 0 axioms; $13 > 9$ at $q=4$).

## Verification
- **Python (zero-float):** `python -W error contributions/2026-12-01_grid_complexity_pascal_rotation_sharp/src/verify_grid_complexity_sharp.py` -> `OVERALL: ALL PASS`, SHA-256 `8eb5099f7b266fa55fcc1b1d3f649989fa59e00dea61c196fe8eafff2f5ce4b5`.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `contributions/2026-12-01_grid_complexity_pascal_rotation_sharp/lean/GridComplexitySharp.lean` -> `EXIT 0`, `12/12` theorems (`4/12` literally 0-axiom), `0 sorry`, `0 warnings`, `0 Classical.choice` (`2.87s`).
