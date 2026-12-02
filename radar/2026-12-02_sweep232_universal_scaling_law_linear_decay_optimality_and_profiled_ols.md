# Sweep #232 — Universal Scaling Law: Linear-Decay Optimality, Harmonic Identity & Collapse OLS (`arXiv:2611.35517`)

- **Date (UTC):** 2026-12-02T05:49:38Z
- **Original authors:** Zhiqi Bu, Junlin Han, Zeyuan Allen-Zhu, Ashok Cutkosky, Aaron Defazio, Mike Lewis & Lin Xiao ([arXiv:2611.35517](https://arxiv.org/abs/2611.35517))
- **Contribution:** `contributions/2026-12-02_universal-scaling-law-linear-decay-optimality-harmonic-identity-and-profiled-ols-collapse` (#211)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 024bd6d349ee2202`; Lean 4.36.0 `7/7`, `0 Classical.choice`):**
  - Unique linear-decay optimality $p^*=1$ in $s_p(u)=(1-u)^p$: $J(p)/I(p)=(p+1)^2/p = 4 + (p-1)^2/p \ge 4$ (with $p \leftrightarrow 1/p$ duality).
  - Exact finite-$T$ discrete linear-decay identity $\Sigma_{\mathrm{lin}}(T) = \frac{2}{T}(T-1+H_{T-1}) \in [2,3)$ (zero $\log T$ blowup) vs. constant-LR $\Sigma_{\mathrm{const}}(T)=H_{T-1}=\Omega(\log T)$.
  - Interior-progress AM–GM log-tightening $\eta^* \propto (T\log T)^{-1/2}$, universal list-inductive pairwise-vs-centroid equivalence (App. C.1), universal profiled-OLS variance completion (App. C.2), and MoE TPP ratio-locking.
