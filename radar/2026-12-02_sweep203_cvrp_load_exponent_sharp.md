# Sweep #203 — `arXiv:2611.40742` (Exact CVRP: Universal Load-Exponent Breakthrough $\gamma > 0.37013 > 1 - \log_3 2$, Exact Single-Anchor Ceiling $\gamma_{1/2}$ & Optimal Geometric Threshold Grid)

- **Date:** 2026-12-02 | **Contribution:** #184 | **Opportunity:** `OPP-2026-12-02-227`
- **Paper:** *Exact Capacitated Vehicle Routing in Base-Two Exponential Time* (`arXiv:2611.40742`, `cs.DS`)
- **Artifact:** [`contributions/2026-12-02_cvrp_load_exponent_sharp/NOTE.md`](../contributions/2026-12-02_cvrp_load_exponent_sharp/NOTE.md)

## Key Unconditional Breakthroughs
1. **Universal load-exponent breakthrough (`th:load`):** Adding zero-overhead downward-closed cardinality filters $H_0$ ($q_i > Q - u$, excluded) and $H_1$ ($q_i > (Q-u)/2$, at most $a$) + 2-variable exponential tilt certifies **$\gamma \ge 0.37013039 > 1 - \log_3 2 \approx 0.36907025$** across ALL CVRP instances (via a 7-interval exact rational cover of $\theta = u/Q \in (0, 1]$), within $2.3 \times 10^{-7}$ of the exact single-anchor ceiling $\gamma_{1/2} \approx 0.37013062$, while the $\theta$-adaptive curve $\gamma(\theta) \to 1/2$ at BOTH $\theta \to 0^+$ and $\theta \to 1^-$ (up to `+35.5%` bigger saving!).
2. **Exact ceiling & Line-230 benchmark:** Proves $\gamma_{1/2}$ is the exact information-theoretic ceiling of single-anchor load splits (attained at $q_i \in \{0, Q/2\}$), and cuts the paper's Line-230 benchmark ($\theta = 2/5, W = n/5$) from $1.90025^n$ down to **`< 1.87576^n`** ($\gamma_{\text{unif}}(2/5) > 0.462663$, `+25.36%` bigger saving).
3. **Provably minimum-cardinality threshold grid (`th:base` / Alg. 1):** $g_0 = 0, g_{r+1} = g_r + \lfloor g_r/(b-1)\rfloor + 1$ cuts pass counts by **`2.70×`** at $b=65$ ($D \le 2^{20}$), **`1.90×`** cumulatively ($b=1..64$), and **`2/\ln 2 > 2.8853×`** asymptotically at $b = 2^m + 1$.
4. **Tightened `th:conv` base:** Exact integer crossing certificate tightens `2.70172^n -> 2.701715^n` ($\tau = 1157/4000$).
5. **Verification:** Zero-float exact-$\mathbb{Q}$ Python verifier (`OVERALL: ALL PASS`, SHA-256 `346888a1f6e20bd79f1ae84d5f04ea45366a8d48fcdbd79e404d9818b3e39102`) + Lean 4.36.0 (`12/12` theorems, `2/12` 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`).
