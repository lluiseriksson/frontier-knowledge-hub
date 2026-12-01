# Radar Sweep #177 — Pairwise Fair Clustering via Scalar Repair on Tree Embeddings (`arXiv:2611.40409`)

- **Date:** 2026-12-01
- **Paper:** Ali Vakilian, *"Tight Approximations for Pairwise Fair Clustering via Scalar Repair on Tree Embeddings"* (`arXiv:2611.40409`, `cs.DS`)
- **Contribution:** #172 (`contributions/2026-12-01_pairwise_fair_clustering_sharp/`)
- **Opportunity ID:** `OPP-2026-12-01-201`
- **Status:** **RESOLVED & FORMALIZED** (`7/7` zero-float exact-$\mathbb{Z}/\mathbb{Q}$ PASS, `8/8` Lean 4.36.0 theorems, `0 Classical.choice`)

## Key Findings & Sharpenings
1. **Universal $(\ell - 1)t$ LP Integrality Gap for ALL Real $t > 1$:** Removed Proposition 17's $t \ge 2$ restriction (covering the four-fifths rule $t = 5/4$ via $q = \max(1, \lceil 1/(t-1) \rceil) = 4$).
2. **`n^2 ×` Real-$t$ DP Speedup ($O(m^2 n^4) \to O(m^2 n^2)$):** Proved exact subtree cap-slack compression $0 \le \lfloor t b \rfloor - c(u) \le \max(0, \min(m_u, b) - 1) < m_u$, cutting states from $O(m n^2)$ to $O(m n)$ and merge time to $O(m^2 n^2)$ (`12,006` compositions verified exhaustively + full list proof in Lean).
3. **Exponential $4^{z-1}\times$ Leading $\OPT$-Coefficient Reduction in Theorem 13:** Direct triangle bound $d(\sigma(p), f_r) \le 2(d(p, c_r^\star) + d(p, \sigma(p)))$ + asymmetric $(1 + \eta)$ convexity cuts OPT coeff $2^{4z-1} \to 2^{2z+1}$ (`4×` at $z=2$, `16×` at $z=3$, `64×` at $z=4$) and slashes total $k$-means leading constant `407.84 -> <= 186.60` (`2.19×` on same 2-HST).
4. **Exact Algebraic $3/2\times$ Free Constant Gain via 4-HST:** Pass-2 factor drops $4 \to 8/3$ at $\sigma = 4$ while $\ln 4 = 2 \ln 2$ cancels algebraically against FRT distortion, cutting the combined factor by exact $3/2\times$ across all $z \ge 1$ (boosting total $k$-means gain to **`3.28×`**, `<= 124.40`).

## Verification
- Verifier: `contributions/2026-12-01_pairwise_fair_clustering_sharp/src/verify_pairwise_fair_clustering_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `82a12f3c51b4158df9345b8e39230e9f4c81dfc466a943d91a57ec1d69dd0cfe`)
- Lean 4.36.0: `contributions/2026-12-01_pairwise_fair_clustering_sharp/lean/PairwiseFairClusteringSharp.lean` (`8/8` thms, `1/8` 0-axiom, `0 Classical.choice`, `2.33s`)
