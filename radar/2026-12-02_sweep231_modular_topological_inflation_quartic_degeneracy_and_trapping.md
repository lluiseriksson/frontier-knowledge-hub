# Sweep #231 — Topological Inflation from a Modular Symmetry (`arXiv:2611.37441`)

- **Date (UTC):** 2026-12-02T05:49:38Z
- **Original authors:** Xin Wang & Tsutomu T. Yanagida ([arXiv:2611.37441](https://arxiv.org/abs/2611.37441))
- **Contribution:** `contributions/2026-12-02_modular-topological-inflation-sl2z-selection-quartic-degeneracy-and-exact-trapping-boundary` (#210)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 0773bc8c8be7457e`; Lean 4.36.0 `7/7`, `0 Classical.choice`, `3` axiom-free):**
  - Exact $\mathrm{SL}(2,\mathbb{Z})$ stabilizer orders (`4` at $i$, `6` at $\omega$), Hilbert-series proof that $k_\phi=3$ is the unique minimal odd weight admitting $X\phi^2$, and exact $\mathbb{Z}[\omega]/\mathbb{Z}[i]$ elliptic vanishing ($E_4(\omega)=0, E_6(i)=0$) & all-order tadpole immunity.
  - Complete exact verification of eq. (15) $\to$ eq. (20) (`15` monomials of $\alpha_6$) and exact quartic degeneracy-breaking identity $\Delta\alpha_6 = -c\kappa/32 + g_4 g/4$ along $k_3 + 8g_4 = c$.
  - Exact non-truncated full-potential trapping quadratic $g k_1 y^2 - 2(k_1-g-gk_1)y + 4\kappa = 0$ ($k_3=g_4=0$) with universal $\kappa\to 0^+$ trapping onset $g_{\mathrm{trap}}^* = 1 - 1/\sqrt{2} \in (0.2928, 0.2929)$.
  - Exact reheating kinematic optimum $u^*=2/3$ ($M_N^*=m_\phi/\sqrt{6}$) and even/odd-$h$ `4x` rate / `2x` temperature boost.
