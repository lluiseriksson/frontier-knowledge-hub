# arXiv:2612.04924 — Sharp Herz Conditions and Optimal Weight Dependence for Matrix-Weighted Besov Multipliers (Cycle #359)

- **Paper:** *Sharp Herz conditions and optimal weight dependence for Fourier multipliers on matrix-weighted Besov spaces* (`arXiv:2612.04924`, `math.FA`, Tengfei Bai, Pengfei Guo, and Jingshi Xu)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #359 (`6,140 / 6,140` cumulative Lean theorems)
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float variational/threshold/Vandermonde/Cantor verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Variational Program Equivalence & Hölder Duality (`Proposition \ref{prop:annular}`, `eq:annular-variational`, `eq:S`, `eq:holder-parameters`):**
   - Verified across `504` feasible rational tuples $(n, p, \delta, \widetilde{\delta}, \rho_1, \rho_2, u, a, b)$ that the optimal $(a^\ast, b^\ast)$ constructed in `lines 1500–1518` satisfies $a^\ast + b^\ast = 1 - 1/u$, $0 \le a^\ast \le 1/p$, $0 \le b^\ast \le 1/p'$, $1/p = a^\ast + 1/v_2$, $1 + 1/v_2 = 1/u + 1/v_1$, attains the exact minimum in `eq:annular-variational`, and agrees identically with the closed-form three-piece convex formula `eq:S`.

2. **Refined Reverse-Hölder Decay Thresholds & Critical Curves (`Theorem \ref{thm:refined-sufficient}`, `Theorem \ref{thm:critical-sharp}`, `Remark \ref{rem:park}`):**
   - Verified the boundary identities $s_p(u)|_{\rho_1=\rho_2=1} = \Gamma(u)$ ($p > 1$) and $s_p(u)|_{\rho=1} = \gamma_\delta(u)$ ($0 < p \le 1$), monotonicity $s_p(u) \le \Gamma(u)$ and $s_p(u) \le \gamma_\delta(u)$ across `90` test configurations, and the paper's worked strict example (`lines 696–699`: $n=1, p=u=2, \delta=\frac{4}{5}, \widetilde{\delta}=\frac{1}{5}, \rho_1=\frac{6}{5}, \rho_2=2 \implies s_2(2) = \frac{17}{30} < \frac{3}{5} = \Gamma(2)$).
   - Verified exact critical-decay characterizations (`s_p(u) = n(1-1/u)` iff `1-1/u >= 1/(p*rho1) + 1/(p'*rho2)` for `p > 1`; `p*s_p(u) = n(1-p/u)` iff `delta=0 or rho*(1-p/u) >= 1` for `0 < p <= 1`) and Park's unweighted limit $W = I_N$ (`Remark \ref{rem:park}`).

3. **Quantitative Characteristic Exponents, $N \ge 3$ Vandermonde Rank, & Cantor Weight Algebra (`Theorems \ref{thm:quantitative}`, `\ref{thm:finite-u-quantitative}`, `Proposition \ref{prop:cantor}`):**
   - Verified $1/p$ vs $2/p$ weight-characteristic gap, fixed-symbol intermediate growth range $2/p - \beta \in (1/p, 2/p]$ (`eq:finite-u-fixed-growth`), exact rank-3 Vandermonde determinant $\det V(1/5, 1/2, 4/5) = 27/500 \neq 0$ underlying `N >= 3` non-collinearity (`Step 1` lines 4431–4440), and exact $2 \times 2$ Cantor matrix identity $F(x)F(y)^{-1}$ with unit off-diagonal cancellation.

## Artifacts
- Zero-float Python verifier: [`verify_matrix_besov_herz.py`](verify_matrix_besov_herz.py)
- Deterministic JSON certificate: [`cert_matrix_besov_herz.json`](cert_matrix_besov_herz.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`MatrixBesovHerz.lean`](MatrixBesovHerz.lean)
