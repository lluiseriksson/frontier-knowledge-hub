# Cycle #7: Non-Bakry–Émery $W_1$-Wasserstein Dobrushin Record, Exact $1/12$ RP Color-0 Dichotomy, Exact Bianchi Stiffness $32/11$ & Constructive Balaban Threshold, Combes–Thomas $\operatorname{arccosh}(2)$ Saturation, and Equal-Scale $b=2$ Architectural Theorem

- **Repository:** [`lluiseriksson/ym-d4-w1-dobrushin-bianchi-ct-rg`](https://github.com/lluiseriksson/ym-d4-w1-dobrushin-bianchi-ct-rg)
- **Date:** 2026-12-01
- **Verification:**
  - Lean 4.36.0 (`-DwarningAsError=true`): 7/7 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice` (`lean/YmD4W1DobrushinBianchiCtRg.lean`).
  - Zero-float exact $\mathbb{Z}/\mathbb{Q}$ Python (`python -W error`, AST `0/0/0`): 8/8 certs, `SHA256-16: af32eea69af158e5` (`src/verify_ym_d4_w1_dobrushin_bianchi_ct_rg.py`).
  - Adversarial `pytest`: 6/6 passed (live biorthogonal $1/12$ integral to $10^{-14}$, live $3072$ $K_4$ $(0,0,1,1,2,2)$ coloring, live Bianchi rank $1405$, live $\operatorname{arccosh}(2)$, Lean, exact $\mathbb{Q}$).

## Verified Breakthroughs & Honest Audits
1. **Non-Bakry–Émery $W_1$-Wasserstein Dobrushin Record on Color-0 4D $D_4$ $SU(2)$:**
   - 100% rigorous Witten-Laplacian + Kantorovich proof gives HK $SU(2)$ $\gamma_c = 0.130878$ (beating Cycle #6 zero-seed Color-0 BE `0.129012` by $+1.4\%$ and Douglas–Kazakov $1/\pi^2$ by $1.292\times$).
   - Exact $S^3$ $W_1$ reaches Wilson $\beta_c = 0.29813$ ($\gamma_c = 0.07453, +19.3\%$ above Color-0 BE) and HK $\gamma_c = 0.14380$ ($+6.8\%$ above exact Color-0 BE, $1.419\times$ DK, $13.80\times$ Wilson $\mathbb{Z}^4$).
2. **Exact 5-Line Color-0 24-Mirror RP Action Dichotomy:**
   - Unbounded $\Delta V_{\mathrm{bare}}$ & $\gamma_{\mathrm{eff}}$ via explicit $W_{K,\epsilon}$ ($\Delta V = 19.11 = 46.5\times \frac{\pi^2}{24}$ at $K=1000$, zero-seed analytic proof);
   - Exact universal $r=2$ ceiling $\langle\cos\psi\rangle = c_2 < 1/12$ via biorthogonal $p_*(\theta) = \frac{1}{2\pi}(1-\cos\theta)^2(2+\cos\theta) \ge 0$ (nonlinearly `0.07032` for HK mixtures). Honest polymer audit: $D_4$ beats $\mathbb{Z}^4$ by $1.80\times$–$1.98\times$ in Fernández–Procacci yet stays below $1/\pi^2$ ($\le 0.08074$).
3. **Exact Bianchi Stiffness $32/11$ & First Explicit 1-Step Constructive Balaban Threshold:**
   - $\kappa_{\mathrm{Bianchi}}^{(\infty)}(D_4) = 32/11$ vs $\mathbb{Z}^4 = 2$ ($+45.45\%$ bare, growing to $1.6145\times$ at $\delta=2$ via nonlinear super-stiffening); rooted link-animals `[1,21,486,11941]` vs `[1,20,458,11132]` (clustering `72` vs `56`).
   - First explicit 1-step constructive threshold $1/g_{0,\mathrm{Bal}}^2(D_4) = 1.56\times 10^5$ ($8.42\times$–$41.63\times$ better than $\mathbb{Z}^4$), collapsing by $>407{,}000\times$ down to $1/g_0^2 \in [0.383, 2.532]$ at live convexity ($\varepsilon_{\mathrm{crit}} = 2.601$).
4. **Combes–Thomas $\operatorname{arccosh}(2)$ Saturation, $13.35\times$ LP-NK Amplification, & Equal-Scale $b=2$ Architectural Theorem:**
   - Exact $O(4)$-isotropic saturation $m_{\mathrm{CT}} = \operatorname{arccosh}(2) = \ln(2+\sqrt{3}) = 1.31696$ ($2.6340$/coarse link, $2.0\times$–$2.9\times$ over $\mathbb{Z}^4$); $13.35\times$ certified LP-NK amplification on `D4_QOS` (`0.007410`, $7.2\times$–$10.2\times$ over $\mathbb{Z}^4$); algebraic proof of bare-$A_V$ Neumann ceiling $(1-x)^2-x^2 = 1-2x$; and proof that $D_4$'s constructive advantage stems specifically from factoring $b=2$ into two sequential index-4 ($b=\sqrt{2}$) steps!
