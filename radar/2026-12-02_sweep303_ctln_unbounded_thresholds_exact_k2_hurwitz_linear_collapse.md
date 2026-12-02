# Sweep #303 — Unbounded CTLN Non-Clique Thresholds: Exact $k=2$ Routh–Hurwitz Determinant & $M=1$ Linear $O(\gamma^{-1})$ Collapse (`arXiv:2612.00072`)

- **Date (UTC):** 2026-12-02T10:31:52Z
- **Original author:** Weida Liu ([arXiv:2612.00072](https://arxiv.org/abs/2612.00072))
- **Contribution:** `contributions/2026-12-02_ctln-unbounded-thresholds-exact-k2-hurwitz-m1-linear-collapse-and-spectrum-audits` (#283)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: ff0e13dfa1175dd1`; Lean 4.36.0 `5/5`, `0 Classical.choice`):**
  - **Author-notifiable exact $k=2$ Hurwitz identity & linear $O(\gamma^{-1})$ collapse:** proves $\Delta_3(t,W) = t^2 W^2 - \frac{t^2(9-t^2)}{4}W - \frac{(1-t^2)^3}{64}$ ($t = 4\gamma$) and universal $M_0 = 1$ strict positivity, slashing Weida Liu's quadratic $R_0(2,q) = \Theta(\gamma^{-2})$ down to linear $W_0 \ge 3 + \frac{1}{16\gamma}$ (`147x` smaller at $q=2$ with core $S=10$, `10,647x` at $q=2.9$, `38,427x` at $q=2.99$!).
  - Exact pure-$\mathbb{Q}$ Faddeev–LeVerrier verification of $\det(\lambda I_{3k} - M_{\mathrm{eff}}) = \lambda^k(E_k + \frac{1}{2k}E_k')$ for $k=2,3,4$ and Lemma 2.1 test-point determinants.
