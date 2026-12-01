# Contribution #172 — Pairwise Fair Clustering via Scalar Repair on Tree Embeddings (`arXiv:2611.40409`): Universal $(\ell-1)t$ LP Gap for ALL Real $t > 1$ (Incl. Four-Fifths Rule $t = 5/4$), $n^2\times$ Real-$t$ DP Speedup via Cap-Slack Compression, $4^{z-1}\times$ Leading-Constant Reduction & Exact $3/2\times$ 4-HST Improvement

**Target Paper:** Ali Vakilian, *"Tight Approximations for Pairwise Fair Clustering via Scalar Repair on Tree Embeddings"*, [`arXiv:2611.40409`](https://arxiv.org/abs/2611.40409) (November 2026).  
**Sweep / Opportunity:** Sweep #177 / `OPP-2026-12-01-201`.

---

## Executive Summary of Unconditional Sharpenings

Vakilian (`arXiv:2611.40409`) establishes an $O(\log k)$-approximation for pairwise fair $k$-median and a $2^{O(z)} k^{z-1} \log k$-approximation for pairwise fair $(k, z)$-clustering (in particular $O(k \log k)$ for $k$-means) with exact fairness for every real $t \ge 1$. We unconditionally sharpen **four core results** of the paper:

1. **Universal LP Integrality Gap $\ge (\ell - 1) t$ for ALL Real $t > 1$ (Removing Proposition 17's $t \ge 2$ Restriction & Covering the Four-Fifths Rule $t = 5/4$!):**
   - Proposition 17 (`prop:lpgap`) requires $t \ge 2$, leaving the operational "four-fifths rule" $t = 5/4$ (and all $t \in (1, 2)$) uncovered.
   - For **every** real $t > 1$, set $q := \max\!\bigl(1, \lceil \frac{1}{t - 1} \rceil\bigr)$ ($q = 4$ for $t = 5/4$; $q = 1$ for $t \ge 2$, recovering Proposition 17 verbatim). Place $q$ points of every group $1, \dots, \ell$ at $u$, and $1$ point of groups $1, \dots, \ell - 1$ (and $0$ of group $\ell$) at $v$ with $d(u, v) = 1$.
   - Global feasibility holds since $(t - 1) q \ge 1 \implies q + 1 \le t q$; moving $1/t$ of group $\ell$ from $u$ to $v$ is fractionally feasible at cost $1/t$ since $q \le t(q - 1/t) = t q - 1$; and integral OPT is exactly $\ell - 1$ because $t(q - 1) < q$, so opening both clusters forces every group $a < \ell$ at $u$ to move $\ge 1$ point (cost $\ge 1 + (\ell - 1) = \ell > \ell - 1$).
   - **Result:** Integrality gap $\ge (\ell - 1) t$ holds for **all real $t > 1$**, $\ell \ge 2$, $z \ge 1$.

2. **`n^2 ×` Speedup for Real-$t$ Dynamic Programming (Theorem 16: $O(m n^2) \to O(m n)$ States, $O(m^2 n^4) \to O(m^2 n^2)$ Merge Time via Subtree Cap-Slack Compression!):**
   - For any real $t \ge 1$ and any subtree $u$ with $m_u = |F_u|$ leaves, base $b = h(u) = \sum_{f \in F_u} h_f$, cap sum $c(u) = \sum_{f \in F_u} \lfloor t h_f \rfloor$, and $s \le \min(m_u, b)$ active leaves ($h_f \ge 1$), we prove the exact subadditive floor-slack sandwich (`real_t_cap_slack_sandwich`):
     $$0 \;\le\; \lfloor t b \rfloor - c(u) \;\le\; \max(0,\, s - 1) \;\le\; \max\bigl(0,\, \min(m_u, b) - 1\bigr) \;<\; m_u \;\le\; m.$$
   - Therefore, for each $b \in \{0, \dots, n\}$, $c(u)$ takes at most **$m_u \le m$** distinct values (not $m n$!), slashing the DP state space from $O(m n^2)$ down to **$O(m n) \le O(k n)$** and table-combination time from $O(m^2 n^4)$ down to **$O(m^2 n^2) \le O(k^2 n^2)$** (and summing $\sum m_{u_1} m_{u_2} = \binom{m}{2} < m^2 / 2$ across any binary merge tree over the $m$ leaves!), restoring the exact $O(n^2)$ dependence of integral $t$!

3. **Exponential `4^{z-1} ×` Leading $\OPT$-Coefficient Reduction in Theorem 13 (`2.19×` Tighter for $k$-Means on the Same 2-HST; `3.28×` Tighter with 4-HST!):**
   - Bounding $d(\sigma(p), f_r) \le d(\sigma(p), c_r^\star) + d(c_r^\star, f_r) \le 2 d(p, c_r^\star) + 2 d(p, \sigma(p))$ directly (avoiding Lemma 9's intermediate power-mean elevation) and using asymmetric weighted convexity $d(p, g)^z \le (1 + 1/\eta)^{z-1} d(p, f)^z + (1 + \eta)^{z-1} d(f, g)^z$ with $\eta \to 0$ eliminates two redundant $2^{z-1}$ factors:
     - The pure $\OPT$ leading coefficient drops from $2^{4z - 1}$ to $2^{2z + 1}$ — an **exact exponential $4^{z-1}\times$ reduction** (`4×` at $z=2$, `16×` at $z=3$, `64×` at $z=4$).
     - For $k$-means ($z = 2$, $\alpha_2 = 5.83$), the leading constant on the **exact same 2-HST** drops from `407.84` (`48*5.83 + 128`) to **`<= 186.60`** (`16(1 + \sqrt{5.83})^2`, **`2.19×` smaller**!).

4. **Exact Algebraic `3/2 ×` (`1.50×`) Free Constant Improvement via $\sigma$-HST Branching Optimization (`2-HST -> 4-HST`):**
   - On a leveled $\sigma$-HST ($\sigma > 1$, weights drop by $1/\sigma$ per level), Pass-2 reconstruction gives $(\sigma - 1) E \le 2\sigma D$, i.e. factor $\frac{2\sigma}{\sigma - 1}$ (`4` at $\sigma=2$, `3` at $\sigma=3$, `8/3` at $\sigma=4$), while FRT distortion scales as $\frac{\sigma}{\ln \sigma} \log(m + 1)$.
   - At $\sigma = 4$, $\ln 4 = 2 \ln 2$ **cancels algebraically**, reducing the combined constant $\frac{2\sigma^2}{(\sigma - 1)\ln \sigma}$ from $\frac{8}{\ln 2}$ ($\sigma = 2$) to $\frac{16}{3 \ln 2}$ ($\sigma = 4$) — an **exact $3/2\times$ free improvement** across ALL $z \ge 1$ (including $k$-median $z=1$, and boosting total $k$-means constant reduction to **`3.28×`**, `407.84 -> <= 124.40`)!

---

## Verification & Formalization Artifacts

| Artifact | Result | Key Metrics |
|---|---|---|
| [`src/verify_pairwise_fair_clustering_sharp.py`](src/verify_pairwise_fair_clustering_sharp.py) | **`OVERALL: ALL PASS`** (`7/7` checks, `python -W error`) | Pure stdlib exact $\mathbb{Z}/\mathbb{Q}$; `12,006` cap-slack compositions + end-to-end Pass-2 (`t=2` & `t=5/4`); `SHA-256: 82a12f3c51b4158df9345b8e39230e9f4c81dfc466a943d91a57ec1d69dd0cfe` |
| [`certificates/pairwise_fair_clustering_sharp_cert.json`](certificates/pairwise_fair_clustering_sharp_cert.json) | Certified JSON | Universal LP gap witnesses, $k$-means exact $\mathbb{Q}$ ratios, Pass-2 tests |
| [`lean/PairwiseFairClusteringSharp.lean`](lean/PairwiseFairClusteringSharp.lean) | **`LEAN_EXIT=0`** (`-DwarningAsError=true`, `2.33s`) | **`8/8` theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`1/8` 0-axiom!) |

### Lean 4.36.0 Theorems Formalized (`0 Classical.choice`)
1. `PairwiseFairClusteringSharp.base_window_minkowski_add` — Lemma 10(ii) exact Minkowski additivity $I(b_1) + I(b_2) = I(b_1 + b_2)$ with constructive decomposition.
2. `PairwiseFairClusteringSharp.pass2_same_sign_error_bound` — Lemma 12 Eq. `(eq:reconstruct)` one-level Pass-2 error bound for arbitrary child lists.
3. `PairwiseFairClusteringSharp.sigma_hst_pass2_factor` — Generalized $\sigma$-HST reconstruction inequality $(\sigma - 1) E \le 2 \sigma D$.
4. `PairwiseFairClusteringSharp.real_t_cap_slack_sandwich` — Exact subadditive floor-slack sandwich $c \le \lfloor p b / d \rfloor \le c + (s - 1)$ over arbitrary leaf-base lists.
5. `PairwiseFairClusteringSharp.universal_lp_gap_all_real_t_gt_1` — Universal $(\ell - 1) t$ LP integrality gap for all real $t = p/d > 1$.
6. `PairwiseFairClusteringSharp.weighted_cauchy_schwarz_z2` — Weighted quadratic convexity $u v (x + y)^2 \le (u + v)(v x^2 + u y^2)$.
7. `PairwiseFairClusteringSharp.exponential_opt_coeff_reduction` — Exact exponential reduction $2^{4z-1} = 4^{z-1} \cdot 2^{2z+1}$ for all $z \ge 1$.
8. `PairwiseFairClusteringSharp.exact_numeric_certificates` — 0-axiom certificates for $k$-means (`> 2.18×` on 2-HST, `> 3.27×` on 4-HST) and four-fifths rule $t = 5/4$.

---

## Reproducibility

```bash
python -W error contributions/2026-12-01_pairwise_fair_clustering_sharp/src/verify_pairwise_fair_clustering_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_pairwise_fair_clustering_sharp/lean/PairwiseFairClusteringSharp.lean
```
