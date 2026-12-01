# Frontier Sweep #77 — Sharp Faber Functional Calculus on Ellipses (`arXiv:2611.37648`)

- **Date:** 2026-12-01
- **Source:** Mohamed Rassan Lahwate, *"Sharp Faber functional calculus on ellipses"* ([`arXiv:2611.37648`](https://arxiv.org/abs/2611.37648))
- **Opportunity ID:** `OPP-2026-12-01-97`
- **Contribution #89:** [`contributions/2026-12-01_faber-ellipse-phase-transitions-drury-and-optimal-shift/NOTE.md`](../contributions/2026-12-01_faber-ellipse-phase-transitions-drury-and-optimal-shift/NOTE.md)

## Key Unconditional Breakthroughs
1. **Exact Constant-2 Phase Transition & Sharpness of Constant 3 (Theorem 1):** Proves $R - C = 1 + \frac{\delta(1-s^2)}{1-s\delta}$ with exact maximum $S(\delta) = 1 + \frac{2\delta}{1+\sqrt{1-\delta^2}} \to 3^-$ (proving asymptotic sharpness of `Proposition prop:boundary-calculus`'s uniform constant $3$ already on scalar sup norms!), exact focal factorization $(2-r)^2 - (d^2+c^2) = \frac{s^2(3-4\delta+s^2\delta)}{1-s^2\delta}$ proving $K_1(\delta) = 2 \iff 0 \le \delta \le \frac{3}{4}$ (aspect ratio $\le 7$), pure focal breach window $(\frac{3}{4}, \frac{4}{5}]$, and exact crossover $\frac{104}{125} < \delta_{\mathrm{sf},1}^* < \frac{833}{1000}$.
2. **Elliptic Drury Constant $K_2(\delta)$ & Silver-Ratio Three-Regime Rigidity (Theorem 2):** Proves $(r-c) - (R-C) = -\frac{s(1+s)(1-\delta)^2}{(1-s^2\delta)(1-s\delta)} < 0$ everywhere and classifies `Corollary cor:canonical-equality` ($\rho = 2$) into three exact regimes: pure focal rigidity ($0 \le \delta \le \frac{1}{3}$, aspect ratio $\le 2$), mixed ($\frac{1}{3} < \delta < \sqrt{2}-1$, exact boundary $s_{\mathrm{rig},2}(\delta) = \frac{(1-\delta)-\sqrt{(3\delta-1)(\delta+1)}}{2\delta}$), and **Silver-Ratio pure scalar dominance** ($\delta \ge \sqrt{2}-1$, aspect ratio $\ge 1+\sqrt{2}$), plus $\frac{97}{250} < \delta_2^* < \frac{389}{1000}$ via global Taylor-at-$s_0$ SOS.
3. **Exact $\rho = 1$ Rigidity Curve (Theorem 3):** Proves $(R-C-r)^2 - (d^2+c^2) = \frac{(1-\delta)^2(1-s^2)(\delta s(2+s)-1)}{(1-s\delta)^2(1-s^2\delta)}$, revealing the exact same aspect-ratio-2 pure focal lock ($0 \le \delta \le \frac{1}{3}$) and exact boundary $s_{\mathrm{rig},1}(\delta) = \sqrt{1+1/\delta}-1$.
4. **Two-Phase Optimal Shift Theorem (Theorem 4):** Exact closed-form $\min_{t\in\mathbb{C}} \Mfr(t)$ governed by $1 - 2s + s^2\delta = 0$, with Phase B rational collapse $M_{\min} = \frac{(1+s)(1-s^2\delta)}{2s(1-s\delta)}$, $t_{\mathrm{opt}} = \frac{(1-s)(\delta s(2+s)-1)}{2s(1-s\delta)}$, and one-line strict Beckermann–Reichel improvement $2 - M_{\min} > 0$ everywhere on $[0,1)\times(0,1)$.
5. **Exact Canonical Crouzeix Ratio $\frac{2}{1+\delta}$ (Theorem 5):** Proves $\|f_{\beta_s}(A_\delta)\| / \|f_{\beta_s}\|_{\infty, K_\delta} \le \frac{2}{1+\delta}$ for all $(\delta, s) \in [0,1)^2$ (equality at $s = 0$) via a 30-term nonnegative integer bivariate Bernstein certificate on $[0,1]^2$.

## Verification
- **Exact Python (`Fraction`, zero floats):** `verify_faber_ellipse_sharp.py` → `OVERALL: ALL PASS` (SHA-256 `777def28e70d1e9f...`).
- **Lean 4.36.0 (`-DwarningAsError=true`, zero imports):** `FaberEllipseSharp.lean` → `16/16` theorems (`3` literally 0-axiom + `13` `[propext, Quot.sound]` via constructive `Poly3` reflection), `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `EXIT 0` (`25.00s`).
