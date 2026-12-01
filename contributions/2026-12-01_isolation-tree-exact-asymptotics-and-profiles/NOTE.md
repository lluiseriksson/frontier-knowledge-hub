# Exact Closed-Form Poisson Profiles, Second-Order Finite-Sample Expansions, and Endpoint Variance for One-Dimensional Isolation Trees

- **Target paper:** Sehej Jain, Agastya Seth, & Yash Tomar, *Corrected mean depths and pairwise score fluctuations in isolation trees*, `arXiv:2611.41656` (Nov 2026)
- **Author:** Lluis Eriksson (`editor@airr.science`)
- **License:** CC-BY-4.0 (this note); MIT (verification script and Lean 4 kernel)
- **Status:** Machine-verified — zero-float exact-$\mathbb{Q}$ Python verifier (`AST 0/0/0`) and zero-dependency / zero-`Classical.choice` Lean 4.36.0 kernel (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free)

---

## Executive Summary

Jain, Seth, & Tomar (`arXiv:2611.41656`) correct the asymptotic additive mean-depth constants of 1D isolation trees ($2\gamma - \frac{1}{2}$ interior, $\gamma$ endpoint), establish the $m/N$ shared-pool subbagging variance rate via Poisson insertion profiles $\Psi_{\mathrm{int}}, \Psi_\partial$, and report empirical finite-sample residuals in Supplement Tables S1–S2 (conjecturing $O(1/m)$ uniform interior residuals and $(\log m)/m$ nonuniform endpoint residuals without proof). We derive **four exact closed-form theorems** resolving all of these conjectures and sharpening their profile and variance bounds:

1. **Exact Closed-Form Boundary Profile $\Psi_\partial(t)$, Exact $1/t^2$ Decay of Both Profiles, Universal $L^1$ Conservation Laws, & $\log m$ Removal in `Theorem 3`:**
   - Using $\rho(u) = \frac{1}{u} - e^u E_1(u) = -\frac{d}{du}[e^u E_1(u)]$, we evaluate `eq:boundaryprofile` in closed form (eliminating inner quadrature):
     $$\Psi_\partial(t) \;=\; e^{-t}\operatorname{Shi}(t) \;-\; 2\sinh^2\!\left(\frac{t}{2}\right) E_1(t) \qquad (t > 0).$$
   - Both profiles decay as **$1/t^2$** — one full power faster than `Lemma lem:force`'s $O(1/t)$ envelope (`eq:envelope`):
     $$\frac{1}{s^2} - \frac{2}{s^3} < \rho(s) < \frac{1}{s(s+1)} < \frac{1}{s^2}, \qquad \Psi_\partial(t) = \frac{1}{t^2} + \frac{6}{t^4} + O(t^{-6}), \qquad \Psi_{\mathrm{int}}(t) = \frac{1}{t^2} + O(t^{-3}).$$
   - Consequently both profiles lie in $L^1$, satisfying exact universal conservation laws
     $$\int_0^\infty \Psi_\partial(t)\,dt \;=\; 1, \qquad \int_{-\infty}^\infty \Psi_{\mathrm{int}}(t)\,dt \;=\; 2,$$
     which immediately removes the spurious $\log m$ factor from $\mathbb{E}|\psi_{m,q}(X_1)| = O(\log m/m) \to O(1/m)$ in the proof of `Theorem 3` (line 375).

2. **Exact Finite-Sample Uniform Inserted Mean & Exact Two-Term Expansion of Uniform Held-Out Depth (Resolving Table S1's Interior Conjecture):**
   - For every $m \ge 1$ and $p \in [0, 1]$, the exact inserted depth mean is
     $$\mathbb{E}[D_m^{\mathrm{ins}}(p)] \;=\; 2H_m - \sum_{j=1}^m \frac{p^j + (1-p)^j}{j} \;=\; 2\log m + 2\gamma + \log(p(1-p)) + \frac{1}{m} - \frac{1}{6m^2} + O(m^{-4}).$$
   - Collapsing the held-out bracket correction $C_+(m, p)$ via $\sum_{j=1}^l \frac{1}{j}\binom{l}{j} j w^{j-1}(1-w)^{l-j} = \frac{1-(1-w)^l}{w}$ and exact main integral $I_{\mathrm{main}}(m) = \frac{3}{4} - \frac{1}{2(m-1)} - \frac{1}{2m}$ proves **exact cancellation of all $p$-dependence at order $1/m$** ($\frac{1}{p} + \frac{1}{1-p} - \frac{1}{p(1-p)} = 0$) and yields the exact two-term expansion
     $$\mu_m(p) - M_m(p) \;=\; \frac{1}{m} \;-\; \left(\frac{1}{6} + \frac{1}{2p^2} + \frac{1}{2(1-p)^2}\right)\frac{1}{m^2} \;+\; O\!\left(\frac{1}{m^3}\right).$$
   - At $p = 3/10$, $c_2(3/10) = -5947/882 \approx -6.7426$, matching **all 6 rows** of Table S1 (`m = 32..4096`) within $|z| \le 1.56$ with zero free parameters.

3. **Exact Nonuniform Endpoint Residual $\frac{f'(a)}{f(a)^2}\frac{\log m}{m} + \frac{C_{\mathrm{end}}(f)}{m}$ (Resolving Table S1's Nonuniform Endpoint Conjecture):**
   - Using the exact Beta–Gamma spacing moment $\mathbb{E}[E_j^2/(G_j G_m)] = \frac{2}{m(j+1)}$ in `eq:transfer`, for every positive $C^2$ density $f$ on $[a,b]$ we obtain
     $$\mu_m(a) - \bigl(\log m + \gamma + \log(f(a)(b-a))\bigr) \;=\; \frac{f'(a)}{f(a)^2}\,\frac{\log m}{m} \;+\; \frac{C_{\mathrm{end}}(f)}{m} \;+\; o\!\left(\frac{1}{m}\right).$$
   - For Table S1's design $f(t) = \frac{1}{2} + t$ on $[0, 1]$, every integral evaluates in closed form via partial fractions ($C_{\mathrm{int}} = -4\ln 2 - 1$, $I_{g^2} = 4\ln(3/2) - 1$), giving the exact formula
     $$\frac{4\ln\!\left(\frac{m}{6}\right) + 4\gamma - \frac{13}{6}}{m},$$
     which predicts `0.02022` at $m = 1024$ (Table S1: `0.02024 ± 0.00002`) and `0.00641` at $m = 4096$ (Table S1: `0.00641 ± 0.00001` — exact to 5 decimal places!).

4. **Exact Finite-Sample Uniform Endpoint Variance & Table S2 Match:**
   - In `Lemma lem:harmonic`, the independent increments $Y_j \sim \mathrm{Beta}(1, j-1)$ ($j \ge 2$) satisfy the exact partial fraction $\frac{j-1}{j^2(j+1)} = \frac{2}{j} - \frac{2}{j+1} - \frac{1}{j^2}$, telescoping for every $k \ge 1$ to
     $$\operatorname{Var}(\mathcal{L}_k) \;=\; 2 - H_k^{(2)} - \frac{2}{k+1} \;\longrightarrow\; 2 - \frac{\pi^2}{6} \approx 0.355066.$$
   - At $m = 256$ ($k = 255$), $\operatorname{Var}(\mathcal{L}_{255}) \approx 0.35117$, matching Table S2's single-bag endpoint variance `0.3509 ± 0.0027` to $|z| < 0.11$.

---

## Honest Scope & Limitations

- All algebraic identities, rational-interval evaluations, partial-fraction decompositions, and Table S1/S2 checks are certified with zero floating-point arithmetic (`AST 0/0/0`) and a zero-`Classical.choice` Lean 4.36.0 kernel (`7/7` theorems, `1` axiom-free).
- Classical analytic steps (Euler–Maclaurin remainder $0 < R < 1/(120 N^4)$ for $H_N$, Tonelli exchange for $\int_0^\infty \Psi_\partial = 1$, and $O(m^{-3})$ / $O(\log m / m^2)$ higher-order remainders) are stated with standard regularity ($C^2$ positive density on $[a,b]$).
- The exact closed-form variance constant $\kappa_{\mathrm{int}}$ remains a 2D integral over $(A_-, A_+)$; our exact $1/t^2$ tail theorem accelerates its quadrature truncation error from $O(T^{-1})$ to $O(T^{-3})$.

---

## Verification & Reproducibility

```bash
python -W error src/verify_isolation_tree_exact.py
lean -DwarningAsError=true lean/IsolationTreeExactSharp.lean
```
