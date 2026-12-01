# Exact Closed-Form Persistence Constants ($\kappa_4, \kappa_5$), Mixed-Gap & Two-Time Overtaking Asymptotics, and Universal Pitman–Stanley Domination for Two-Species PushASEP

- **Target paper:** Alikhan Aliaidar, Yuncherl Choi, Eunghyun Lee, & Tamirlan Mukazhanov, *Persistence of a first-class particle in the two-species PushASEP*, `arXiv:2611.41824` (Nov 2026)
- **Author:** Lluis Eriksson (`editor@airr.science`)
- **License:** CC-BY-4.0 (this note); MIT (verification script and Lean 4 kernel)
- **Status:** Machine-verified — zero-float exact-$\mathbb{Q}$ Python verifier (`AST 0/0/0`) and zero-dependency / zero-`Classical.choice` Lean 4.36.0 kernel (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

---

## Executive Summary

Aliaidar, Choi, Lee, & Mukazhanov (`arXiv:2611.41824`) establish the persistence decay $\PP_Y(\tau > t) \sim \kappa_N \gamma_N(Y) t^{-(N-1)/2}$ for a first-class particle ahead of $M = N - 1$ second-class particles in the two-species PushASEP, evaluate $\kappa_2 = 1/\sqrt{\pi}$ and $\kappa_3 = 3\sqrt{3}/(4\pi)$ while leaving $\kappa_4 \approx 0.35437$ and $\kappa_5 \approx 0.34010$ to numerical integration (`Remark 2.5`), check $\gamma_3(Y) \ge \frac{\Delta_3(Y)}{2\Delta_2(Y_-)}$ only for $N = 3$ (`Remark 2.7`), and leave two open regimes in `Section 7` (mixed $O(\sqrt{t})$ + $O(1)$ initial gaps and two-time overtaking probabilities $\PP(\tau_m > s, \tau_j > t)$). We resolve all four:

1. **Exact Closed Forms for $\kappa_4$ and $\kappa_5$ (Upgrading `Remark 2.5`):**
   - Expanding $\omega_N(u) = \det[\Phi_{j-i}(u)]_{i,j=1}^N$ in the polynomial-Gaussian basis $u^k \varphi(u)^a \Phi(u)^b$, applying the exact integration-by-parts recurrence $I(k, a, b) = \frac{k-1}{a} I(k-2, a, b) + \frac{b}{a} I(k-1, a+1, b-1)$, and evaluating the two nontrivial base integrals via Sheppard's bivariate normal orthant formula ($\rho_4 = 1/3$, $\rho_5 = 1/4$) gives:
     $$\kappa_4 \;=\; \frac{23\sqrt{2}}{16\pi^{3/2}} \;-\; \frac{1}{64\sqrt{\pi}} \;-\; \frac{\arcsin(1/3)}{32\pi^{3/2}} \;\in\; (0.354365,\, 0.354366),$$
     $$\kappa_5 \;=\; \frac{235\sqrt{5}}{144\pi^2} \;-\; \frac{5\sqrt{3}}{108\pi} \;-\; \frac{5\sqrt{3}\arcsin(1/4)}{54\pi^2} \;\in\; (0.340104,\, 0.340105),$$
     matching `Remark 2.5`'s numerical approximations `0.35437` and `0.34010` to every reported digit.

2. **Complete Resolution of Open Question #1 (`Section 7`, line 1121 — Mixed Macroscopic $O(\sqrt{t})$ + Microscopic $o(\sqrt{t})$ Initial Gaps):**
   - Suppose the rightmost $k \ge 1$ particles $(y_{N-k+1}, \dots, y_N)$ form a microscopic cluster ($y_N - y_{N-k+1} = o(\sqrt{t})$) while the earlier predators satisfy $y_N - y_j = \alpha_j \sqrt{t} + o(\sqrt{t})$ ($\alpha_j > 0$, $1 \le j \le N-k$). Applying `Lemma 6.2` (`lem:colred`) **only** to the rightmost $k-1$ gaps drops the persistence exponent from $(N-1)/2$ to **$(k-1)/2$** (governed solely by the $k-1$ predators within $o(\sqrt{t})$ of the prey):
     $$\mathcal{S}_N(t; Y(t)) \;\sim\; \gamma_k(y_{N-k+1}, \dots, y_N)\,\kappa_{N, k}(\alpha_1, \dots, \alpha_{N-k})\,t^{-(k-1)/2}.$$
   - For $N = 3, k = 2$ ($y_2 - y_1 = c\sqrt{t}$, $y_3 - y_2 = d$ fixed), cofactor IBP + Stein's lemma yield the **exact elementary closed form**
     $$\kappa_{3,2}(c) \;=\; \frac{1}{\sqrt{\pi}}\,\Phi\!\left(c\sqrt{\frac{2}{3}}\right) \;-\; \frac{c^2 + 4}{4\sqrt{\pi}}\,e^{-c^2/4}\,\Phi\!\left(-\frac{c}{\sqrt{6}}\right) \;+\; \frac{\sqrt{3}}{4\pi}\,c\,e^{-c^2/3},$$
     interpolating $\kappa_{3,2}(c) \sim c\cdot\kappa_3$ as $c \to 0^+$ (recovering $\gamma_3\kappa_3 t^{-1}$) and $\kappa_{3,2}(c) \to \kappa_2 = 1/\sqrt{\pi}$ as $c \to \infty$ (decoupling to 2-particle persistence). For $N = 3, k = 1$ ($y_2 - y_1 = o(\sqrt{t})$, $y_3 - y_2 = c\sqrt{t}$), survival is $\Theta(1)$ with limit $P_3(c)$ independent of the fixed lower gap $g$ and satisfying $P_3''(c) = \kappa_{3,2}'(-c)$ ($P_3(0) = P_3'(0) = 0$).

3. **Resolution of Open Question #2 (`Section 7`, line 1129 — Two-Time Overtaking Asymptotics):**
   - For $R(0) \ge m > j \ge 1$ and $s = \theta t$ ($\theta \in (0, 1)$), combining `Theorem 2.9` (`thm:joint`) at time $s$ with our Case A ($k = 1$) macroscopic survival limit $P_{j+1}$ over $(1-\theta)t$ yields
     $$\PP(\tau_m > \theta t,\; \tau_j > t) \;\sim\; \gamma_{m+1}(Y^{(m)})\,(\theta t)^{-m/2} \int_{u_1 < \dots < u_{m+1}} Q_{m+1}(u)\,P_{j+1}\!\left(\sqrt{\frac{\theta}{1-\theta}}\,(u_1, \dots, u_j, u_{m+1})\right) du,$$
     proving that the two-time tail retains exponent $t^{-m/2}$ with strictly positive limiting conditional survival probability $\PP(\tau_j > t \mid \tau_m > \theta t) \in (0, 1)$ (explicitly using $P_2(c) = \operatorname{erf}(c/2)$ when $m = 2, j = 1$).

4. **Universal Physical-Over-Auxiliary Domination for All $N \ge 2$ (Extending `Remark 2.7` Beyond $N = 3$):**
   - For **every** $N \ge 2$ and every ordered $Y = (y_1 < \dots < y_N)$, writing $a_j = y_N - y_{N-j}$ ($1 \le a_1 < \dots < a_M$, $M = N - 1$), we prove by induction on $M$ (via the exact falling-product Hockey-Stick identity at packed starts and strict unit-increment monotonicity of $P_M(a_1,\dots,a_M) = \sum_{r=1}^{a_1}\prod_{j=2}^M(a_j-r) - \frac{a_1}{M}\prod_{j=2}^M a_j$) that
     $$\gamma_N(Y) \;\ge\; \frac{\Delta_N(Y)}{(N-1)!\,\Delta_{N-1}(Y_-)} \;=\; \frac{1}{(N-1)!}\prod_{j=1}^{N-1}(y_N - y_j),$$
     with **equality if and only if** the second-class particles $Y_-$ are packed.

---

## Honest Scope & Limitations

- All symbolic determinant expansions, Sheppard rational coefficients, exact-$\mathbb{Q}$ intervals for $\kappa_4, \kappa_5$, Stein/antiderivative identities, mixed-gap exponent counts, and exhaustive $N = 3, 4, 5$ domination checks are verified with zero floating-point arithmetic (`AST 0/0/0`) and a zero-`Classical.choice` Lean 4.36.0 kernel.
- Classical Gaussian integration steps (Sheppard's bivariate orthant identity $\Pr(Z_1 < 0, Z_2 < 0) = \frac{1}{4} + \frac{1}{2\pi}\arcsin\rho$ and dominated convergence for the macroscopic and two-time limits) follow directly from `Lemma 6.3` (`lem:llt`) and `Theorem 2.9` (`thm:joint`).
- Exact closed-form evaluation of $\kappa_6$ requires a 4D normal orthant volume (which has no elementary $\arcsin$ reduction in general); our IBP + determinant framework reduces it directly to the single orthant constant $I(0, 2, 4)$.

---

## Verification & Reproducibility

```bash
python -W error src/verify_pushasep_exact_sharp.py
lean -DwarningAsError=true lean/PushAsepExactSharp.lean
```
