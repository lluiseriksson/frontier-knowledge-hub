# Sweep #229 — One Temperature to Rule Them All? Exact Pass@K Thresholds & Boundary Clamping (`arXiv:2611.13077`)

- **Date (UTC):** 2026-12-02T05:22:21Z
- **Original authors:** Aviv Orly, Ori Shem-Ur & Yaron Oz ([arXiv:2611.13077](https://arxiv.org/abs/2611.13077))
- **Contribution:** `contributions/2026-12-02_passk-multi-temperature-exact-short-sampling-boundary-clamping-and-jensen-bias` (#207)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: e71ba830043b15ec`; Lean 4.36.0 `7/7`, `0 Classical.choice`, `2` axiom-free):**
  - Exact $K$-independent non-asymptotic Short-Sampling threshold $P_E > 2P_C - P_C^2$ (and $M$-expert $P_E > 1-(1-P_C)^M$), with explicit quadratic-gap witness $(P_C=1/4, P_E=15/32)$ beating compromise for all even $K\ge 2$ despite failing first-order $P_E > 2P_C$.
  - Weighted two-expert AM–GM boundary-clamping condition $\max(r/(1-r),(1-r)/r)(1-P_E)^K \le 1$ and exact excess $(r q^K - (1-r))^2 > 0$ past $r_{\mathrm{crit}}$ (repairing unconstrained eq. (zap:eq:snape)).
  - Universal Jensen heterogeneity bias in non-symmetric expert sampling, Goldilocks strict peak bound, exact rational sandwich $1.6487 < \sqrt{e} < 1.6488 < 2$, and refined $\le \min(n, K)$ discrete Carathéodory saturation.
