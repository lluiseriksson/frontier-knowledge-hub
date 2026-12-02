# Topological Inflation from a Modular Symmetry — Exact $\mathrm{SL}(2,\mathbb{Z})$ Weight Selection, Quartic Degeneracy Breaking, Non-Truncated Trapping Boundary $g_{\mathrm{trap}}^* = 1 - 1/\sqrt{2}$ & Reheating Optimum

- **Source paper:** Xin Wang & Tsutomu T. Yanagida, *"Topological Inflation from a Modular Symmetry"*, [arXiv:2611.37441](https://arxiv.org/abs/2611.37441) (2026).
- **Author attribution vs. our verified extensions:**
  - **Original authors (Wang & Yanagida):** Realization of $\mathbb{Z}_2$ topological inflation via the central element $R = -I \in \mathrm{SL}(2,\mathbb{Z})$ acting on an inflaton $\phi$ of odd modular weight $k_\phi = 3$, stabilization at $\tau = \omega$ vs. $\tau = i$, scalar potential eq. (15), hilltop expansion eq. (20) ($\kappa, \alpha_4, \alpha_6$), and reheating into right-handed neutrinos and top three-body decay eqs. (21)–(22).
  - **Our formally verified exact theorems (pure-$\mathbb{Q}$ Python + zero-dependency Lean 4.36.0 with `0 Classical.choice`, `3` axiom-free):**
    1. **Exact $\mathrm{SL}(2,\mathbb{Z})$ Stabilizer & Modular-Form Hilbert-Series Selection:** Exact $2\times 2$ matrix certification ($S^2=R=-I$, $R^2=I$, $(ST)^3=+I$, $|\mathrm{Stab}(i)|=4$, $|\mathrm{Stab}(\omega)|=6$), Hilbert series $\frac{1}{(1-t^4)(1-t^6)}$ proving $k_\phi = 3$ is the unique minimal odd weight admitting $X\phi^2$, and exact $\mathbb{Z}[\omega]/\mathbb{Z}[i]$ arithmetic certifying $(-\omega-1)^3 = +1$ (all-order modulus tadpole immunity at $\tau=\omega$), $E_4(\omega) = 0$, and $E_6(i) = 0$.
    2. **Complete Multivariate Certification of Eq. (15) $\to$ Eq. (20):** Exact rational expansion over $\mathbb{Q}[g, k_1, k_3, g_4]$ confirming every single term of $\kappa$, $\alpha_4$, and all `15` monomials of $\alpha_6$.
    3. **Exact Quartic Degeneracy-Breaking Identity:** Along any constant-$\alpha_4$ iso-surface $k_3 + 8 g_4 = c$, the $\kappa$-dependence of $g_4$ inside $\alpha_6$ cancels identically:
       $$\Delta\alpha_6 = -\frac{k_3 \kappa}{32} + \frac{g_4(g - \kappa)}{4} = -\frac{c\kappa}{32} + \frac{g_4 g}{4},$$
       leaving a purely $\kappa$-independent $g_4 g / 4$ splitting (with $\sim 8g/\kappa \sim 200\times$ higher sensitivity to $g_4$ than $k_3$ in the inflationary regime $\kappa \sim 10^{-2}$).
    4. **Exact Non-Truncated Full-Potential Trapping Boundary ($k_3 = g_4 = 0$):** Clearing denominators of $V'(y)/V(y) = 0$ ($y = \varphi^2$) on the **full** non-truncated supergravity potential eq. (15) reduces stationary points to the exact quadratic
       $$g k_1 y^2 - 2(k_1 - g - g k_1) y + 4(2g + k_1 - 1) = 0,$$
       with exact trapping discriminant $\Delta_{\mathrm{trap}} = (k_1 - g - g k_1)^2 - 4 g k_1 \kappa > 0$ and universal $\kappa \to 0^+$ trapping onset at the exact quadratic irrational $g_{\mathrm{trap}}^* = 1 - \frac{1}{\sqrt{2}} \in (0.2928, 0.2929)$ (root of $2g^2 - 4g + 1 = 0$).
    5. **Exact Reheating Kinematic Optimum & Even/Odd-$h$ `4×`/`2×` Law:** Universal algebraic identity $\frac{4}{27} - u^2(1-u) = \frac{1}{27}(3u-2)^2(3u+1) \ge 0$ proving unique global maximum at $u^* = 4M_N^2/m_\phi^2 = 2/3$ ($M_N^* = m_\phi/\sqrt{6}$), plus exact `4×` decay-rate and `2×` reheating-temperature ratio between even $h$ and odd $h$.

## Verification Certificates
- **Python verifier:** `src/verify_modular_topological_inflation_sharp.py` (`python -W error`, AST audit `0/0/0`, runtime `0.21s`, `SHA256-16: 0773bc8c8be7457e`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 proof:** `lean/ModularTopologicalInflationSharp.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, **`3` axiom-free**, `7/7` headline theorems, compile `< 2s`).
- **License:** MIT (code/Lean/data), CC-BY-4.0 (notes). Author: Lluis Eriksson (`editor@airr.science`).
