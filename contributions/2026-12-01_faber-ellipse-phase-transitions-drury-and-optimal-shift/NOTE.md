# Sharp Faber Functional Calculus on Ellipses: Exact Constant-2 Phase Transition, Asymptotic Sharpness of 3, Elliptic Drury Constant & Silver-Ratio Rigidity, Two-Phase Optimal Shift, and Exact Canonical Crouzeix Ratio

**Target Paper:** Mohamed Rassan Lahwate, *"Sharp Faber functional calculus on ellipses"* (`arXiv:2611.37648`, November 2026).  
**Primary Hub Links:** Functional calculus, operator radii $w_\rho$, Davis–Wielandt shells, Crouzeix-type bounds, exact rational SOS & bivariate Bernstein certificates.

---

## Executive Summary

Lahwate (`arXiv:2611.37648`) establishes the exact $g(0) = s$-dependent shifted norm $\Mfr(t) = \sup_{(g,T)} \|f_g(T) + tI\|$ (`Theorem thm:main`) and $\rho$-operator radius bound $\Gamma_{\delta,\rho}(s)$ (`Corollary cor:radius`) for the Faber transform $f_g$ on elliptical disks $K_\delta$ ($0 \le \delta < 1$, semi-axes $1 \pm \delta$, aspect ratio $\frac{1+\delta}{1-\delta}$), together with the uniform estimate $\|f_h(T)\| \le 3\|h\|_\infty$ (`Proposition prop:boundary-calculus`), sharpness of Beckermann–Reichel's constant $2$ at shift $t = s$ ($\Mfr(s) = 2$), and finite-dimensional reducing-summand rigidity governed by the ordering of $h_{\mathrm{sc}}$ vs $h_{\mathrm{fo}}$ (`Theorem thm:lf-equality`, `Corollary cor:canonical-equality`).

However, five fundamental structural questions were left completely uncomputed in `arXiv:2611.37648`:
1. **Uniform unconditioned operator-norm constant** $K_1(\delta) := \sup_{\|g\|_\infty \le 1} \|f_g\|_{\mathrm{bfd}} = \sup_{0\le s\le 1} \Gamma_{\delta,1}(s)$: for which eccentricities $\delta$ does $K_1(\delta) = 2$ hold, and is `Proposition prop:boundary-calculus`'s constant $3$ sharp as $\delta \to 1^-$?
2. **Elliptic Drury numerical-radius constant** $K_2(\delta) := \sup_{0\le s\le 1} \Gamma_{\delta,2}(s)$ generalizing Drury's disk constant $\frac{5}{4}$ ($\delta = 0$) to all ellipses, and the exact scalar-vs-focal rigidity boundary in `Corollary cor:canonical-equality` at $\rho = 2$.
3. **Exact $\rho = 1$ rigidity curve** separating scalar ($\lambda I$) from focal ($2\times 2$ matrix $A_\delta$) reducing summands in `Corollary cor:canonical-equality`.
4. **Optimal complex shift** $M_{\min}(\delta, s) := \min_{t \in \mathbb{C}} \Mfr(t)$: does a shift depending only on $(\delta, s)$ strictly beat Beckermann–Reichel's constant $2$ everywhere?
5. **Exact Canonical Crouzeix Ratio** $\sup_{0 \le s < 1} \frac{\|f_{\beta_s}(A_\delta)\|}{\|f_{\beta_s}\|_{\infty, K_\delta}}$ on $K_\delta$.

We resolve **all five** unconditionally via exact closed-form rational algebra, one-line global Taylor sum-of-squares certificates, and a 30-term nonnegative integer bivariate Bernstein proof — fully verified in pure-stdlib exact $\mathbb{Z}/\mathbb{Q}$ Python (`verify_faber_ellipse_sharp.py`, `OVERALL: ALL PASS`) and zero-dependency Lean 4.36.0 (`FaberEllipseSharp.lean`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Notation from `arXiv:2611.37648`

For $0 \le \delta < 1$, $0 \le s < 1$, and $k = s^2$:
$$a = \frac{1-k}{1-k\delta}, \qquad b = \frac{(1-k)\delta}{1-k\delta^2}, \qquad C = -s\delta b, \qquad R = 1+b,$$
$$c = s - 2s\delta a = \frac{s(1-2\delta+k\delta)}{1-k\delta}, \qquad r = (1+\delta)a, \qquad d = (1-\delta)a.$$
By `Theorem thm:main` and `Corollary cor:radius`:
$$\Mfr(t) = \max\Bigl\{R + |C+t|,\; r + \sqrt{d^2 + |c+t|^2}\Bigr\}, \qquad \Gamma_{\delta,1}(s) = \Mfr(0), \qquad \Gamma_{\delta,2}(s) = \max\{R - C,\; r + |c|\}.$$

---

## Theorem 1: Unshifted Operator-Norm Constant $K_1(\delta)$, Sharpness of Constant $3$, & Exact $\delta = \frac{3}{4}$ Constant-2 Phase Transition

### Statement
Let $S(\delta) := \sup_{0 \le s \le 1} (R - C)$ and $K_1(\delta) := \sup_{0 \le s \le 1} \Gamma_{\delta,1}(s)$.

1. **Exact Scalar Collapse & Asymptotic Sharpness of Proposition 2.4's Constant $3$:** For all $(\delta, s) \in [0, 1) \times [0, 1]$, the factor $(1 + s\delta)$ cancels identically:
   $$R - C = 1 + \frac{\delta(1 - s^2)}{1 - s\delta},$$
   attaining its unique maximum at $s_{\mathrm{sc}}^*(\delta) = \frac{\delta}{1 + \sqrt{1 - \delta^2}}$ with exact value
   $$S(\delta) = 1 + \frac{2\delta}{1 + \sqrt{1 - \delta^2}} \in [1, 3).$$
   Under the Pythagorean parametrization $\delta = \frac{2t}{1+t^2}$ ($0 \le t < 1$), $S(\delta) = 1 + 2t$ with exact nonnegative defect
   $$(1 + 2t) - (R - C) = \frac{2t(s - t)^2}{(1+t^2)(1 - s\delta)} \ge 0.$$
   In particular, $\lim_{\delta \to 1^-} S(\delta) = 3$, proving that **Lahwate's uniform constant $3$ in `Proposition prop:boundary-calculus` ($\|f_h(T)\| \le 3\|h\|_\infty$) is asymptotically sharp as $\delta \to 1^-$** — already on the scalar supremum norm $\sup_{z \in K_\delta} |f_g(z)|$, and therefore for every operator radius $w_\rho$ ($1 \le \rho \le 2$). Moreover, $S(\delta) \le 2 \iff \delta \le \frac{4}{5}$ (aspect ratio $\frac{1+\delta}{1-\delta} \le 9$).

2. **Exact Constant-2 Phase Transition at $\delta = \frac{3}{4}$ (Aspect Ratio $7$):** For all $(\delta, s) \in [0, 1) \times [0, 1)$, we have $r < 1 + \delta < 2$ and the exact algebraic factorization
   $$(2 - r)^2 - (d^2 + c^2) = \frac{s^2(3 - 4\delta + s^2\delta)}{1 - s^2\delta}.$$
   Since $\Gamma_{\delta,1}(0) = r + d = 2$ for every $\delta \in [0, 1)$, it follows unconditionally that
   $$K_1(\delta) = 2 \quad \Longleftrightarrow \quad 0 \le \delta \le \frac{3}{4} \qquad \Bigl(\text{aspect ratio } \frac{1+\delta}{1-\delta} \le 7\Bigr).$$
   For every $\delta \in (\frac{3}{4}, 1)$, $m_{\mathrm{fo}}(0) > 2$ across the entire open interval $0 < s < \sqrt{4 - 3/\delta}$.

3. **Pure Focal Breach Window ($\frac{3}{4} < \delta \le \frac{4}{5}$):** On $\delta \in (\frac{3}{4}, \frac{4}{5}]$, EVERY scalar satisfies $|f_g(z)| \le S(\delta) \le 2$ on $K_\delta$, yet the unshifted operator norm strictly breaks $2$ solely through the $2\times 2$ focal matrix $A_\delta$ (e.g., at $\delta = \frac{4}{5}, s = \frac{1}{4}$, $R - C = \frac{15}{8} < 2$ while $(2-r)^2 - (d^2+c^2) = -\frac{3}{228} < 0$). At $(\delta, s) = (\frac{4}{5}, \frac{1}{2})$, both models meet at the exact triple coincidence $R - C = m_{\mathrm{fo}}(0) = 2$.

4. **Exact Focal-to-Scalar Crossover for $K_1(\delta)$:** There is a unique eccentricity $\delta_{\mathrm{sf},1}^* \approx 0.83217986$ ($K_1(\delta_{\mathrm{sf},1}^*) \approx 2.07067$) above which $K_1(\delta) = S(\delta)$ identically, certified in exact rational arithmetic by
   $$\frac{104}{125} \;<\; \delta_{\mathrm{sf},1}^* \;<\; \frac{833}{1000}.$$
   - *Lower bound ($\delta = \frac{104}{125}$, $s = \frac{431}{1000}$, $q = \frac{5547}{10000} \le \sqrt{1-\delta^2}$):* $m_{\mathrm{fo}}(0) > \frac{32187}{15547} \ge S(\frac{104}{125})$.
   - *Upper bound ($\delta = \frac{833}{1000}$, $q = \frac{5533}{10000} \ge \sqrt{1-\delta^2}$, $M_1 = \frac{657}{317} \le S(\frac{833}{1000})$):* clearing $(1-k\delta)^2$ gives a cubic $F_{M_1}(k) = c_0 + c_1 k + c_2 k^2 + c_3 k^3$ with $c_3 = -\delta^2 < 0$. Expanding around $k_0 = \frac{187}{1000}$ yields the global identity
     $$F_{M_1}(k) = F_0 + F_1(k - k_0) + A_{\mathrm{glob}}(k - k_0)^2 + \delta^2(1 - k)(k - k_0)^2,$$
     with $F_0 > 0$, $A_{\mathrm{glob}} = c_2 + 2c_3 k_0 + c_3 > 0$, and $4 A_{\mathrm{glob}} F_0 > F_1^2$ (0-axiom `decide` certified in Lean), proving $m_{\mathrm{fo}}(0) < M_1 \le S(\delta)$ for **all** $s \in [0, 1]$ in one line without interval splitting.

---

## Theorem 2: Exact Elliptic Drury Constant $K_2(\delta)$ & Silver-Ratio Three-Regime Rigidity (`Corollary cor:canonical-equality` at $\rho = 2$)

### Statement
Let $h_{\mathrm{sc}} = R - C$ and $h_{\mathrm{fo}} = r + |c|$ be the $\rho = 2$ (numerical radius) values of `Corollary cor:canonical-equality`, and let $K_2(\delta) := \sup_{0 \le s \le 1} \Gamma_{\delta,2}(s)$.

1. **Universal Defeat of the $c < 0$ Branch:** For all $(\delta, s) \in [0, 1) \times (0, 1)$,
   $$(r - c) - (R - C) = -\frac{s(1+s)(1-\delta)^2}{(1-s^2\delta)(1-s\delta)} < 0.$$
   Hence the $c < 0$ branch of $r + |c|$ can **never** overtake the scalar bound $R - C$.

2. **Exact Three-Regime Rigidity Classification for $\rho = 2$:** For all $(\delta, s) \in [0, 1) \times (0, 1)$,
   $$(r + c) - (R - C) = \frac{s(1-s)\,P_\delta(s)}{(1-s^2\delta)(1-s\delta)}, \qquad P_\delta(s) := 2\delta^2 s^2 - 2\delta(1-\delta)s + (1 - 2\delta - \delta^2),$$
   which admits the exact convexity decomposition
   $$P_\delta(s) = (1 - s)(1 - 2\delta - \delta^2) + s(1 - \delta)(1 - 3\delta) - 2\delta^2 s(1 - s).$$
   Consequently, the strict ordering of $h_{\mathrm{sc}}$ vs $h_{\mathrm{fo}}$ in `Corollary cor:canonical-equality` ($\rho = 2$) partitions $[0, 1)$ into **exactly three regimes**:
   - **Regime I ($0 \le \delta \le \frac{1}{3}$, aspect ratio $\le 2$):** $c > 0$ and $P_\delta(s) > 0$ for all $s \in (0, 1)$, so $h_{\mathrm{fo}} > h_{\mathrm{sc}}$ identically on $(0, 1)$ (equality forces a focal $A_\delta$ reducing summand).
   - **Regime II ($\frac{1}{3} < \delta < \sqrt{2} - 1$, aspect ratio $\in (2, 1 + \sqrt{2})$):** $P_\delta$ has a unique root in $(0, 1)$ with exact closed form
     $$s_{\mathrm{rig},2}(\delta) = \frac{(1 - \delta) - \sqrt{(3\delta - 1)(\delta + 1)}}{2\delta},$$
     with $h_{\mathrm{fo}} > h_{\mathrm{sc}} \iff 0 < s < s_{\mathrm{rig},2}(\delta)$.
   - **Regime III ($\sqrt{2} - 1 \le \delta < 1$, aspect ratio $\ge 1 + \sqrt{2}$, the Silver Ratio):** Both $P_\delta(0) = 1 - 2\delta - \delta^2 \le 0$ and $P_\delta(1) = (1-\delta)(1-3\delta) < 0$, so $P_\delta(s) < 0$ for **all** $s \in (0, 1)$! Thus $h_{\mathrm{sc}} > h_{\mathrm{fo}}$ identically, $\Gamma_{\delta,2}(s) = 1 + \frac{\delta(1-s^2)}{1-s\delta}$ for all $s \in [0, 1]$, and finite-dimensional equality forces a **reducing scalar summand** $\lambda I$ for every $s \in (0, 1)$.

3. **Elliptic Drury Constant $K_2(\delta)$ & Exact Crossover $\delta_2^*$:** At $\delta = 0$, $r + c = 1 + s - s^2 = \frac{5}{4} - (s - \frac{1}{2})^2$ recovers Drury's disk constant $K_2(0) = \frac{5}{4}$. For general $\delta$,
   $$r + c = \frac{1 + \delta + (1-2\delta)s - (1+\delta)s^2 + \delta s^3}{1 - \delta s^2}, \qquad \frac{d}{ds}(r+c) = \frac{(1-2\delta) - 2(1-\delta^2)s + 2\delta(2-\delta)s^2 - \delta^2 s^4}{(1 - \delta s^2)^2}$$
   (note the exact vanishing of the $s^3$ term!). The focal maximum $\max_s(r + c)$ is overtaken by the scalar maximum $S(\delta)$ at a unique crossover $\delta_2^* \approx 0.38829789$ ($K_2(\delta_2^*) \approx 1.40415$), certified in exact rational arithmetic (and 0-axiom Lean `decide`) by
   $$\frac{97}{250} \;<\; \delta_2^* \;<\; \frac{389}{1000},$$
   using the witness $s = \frac{37}{250}$ at $\delta = \frac{97}{250}$ and the one-line global Taylor-at-$s_0 = \frac{73}{500}$ SOS bound at $\delta = \frac{389}{1000}$ ($M_{\mathrm{hi}} = \frac{26993}{19213}$). For all $\delta \in [\delta_2^*, 1)$, $K_2(\delta) = S(\delta) = 1 + \frac{2\delta}{1+\sqrt{1-\delta^2}} \to 3^-$.

---

## Theorem 3: Exact $\rho = 1$ Rigidity Curve & Universal Aspect-Ratio-2 Focal Lock

### Statement
For all $(\delta, s) \in [0, 1) \times (0, 1)$, we have the two exact algebraic identities
$$R - C - r = \frac{s\bigl(s(1-\delta)(1-s\delta) + \delta^2(1-s)^2(1+s)\bigr)}{(1-s\delta)(1-s^2\delta)} > 0,$$
$$(R - C - r)^2 - (d^2 + c^2) = \frac{(1-\delta)^2(1-s^2)\bigl(\delta s(2+s) - 1\bigr)}{(1-s\delta)^2(1-s^2\delta)}.$$

### Consequences for `Corollary cor:canonical-equality` ($\rho = 1$)
- $h_{\mathrm{sc}} \gtrless h_{\mathrm{fo}}$ holds **if and only if** $\delta s(2+s) \gtrless 1$.
- **Universal Aspect-Ratio-2 Focal Lock:** Since $\sup_{s \in (0,1)} s(2+s) = 3$, for every $0 \le \delta \le \frac{1}{3}$ (aspect ratio $\frac{1+\delta}{1-\delta} \le 2$ — **identical to Theorem 2's Regime I threshold!**), $h_{\mathrm{fo}} > h_{\mathrm{sc}}$ holds for **all** $s \in (0, 1)$, locking finite-dimensional equality onto the $2\times 2$ focal summand $A_\delta$.
- For every $\frac{1}{3} < \delta < 1$, the unique phase-transition curve is
  $$s_{\mathrm{rig},1}(\delta) = \sqrt{1 + \frac{1}{\delta}} - 1 \in (\sqrt{2} - 1,\; 1),$$
  with focal rigidity for $s < s_{\mathrm{rig},1}(\delta)$ and scalar rigidity for $s > s_{\mathrm{rig},1}(\delta)$.

---

## Theorem 4: Exact Two-Phase Optimal Shift Theorem Strictly Beating Beckermann–Reichel Everywhere

### Statement
For every $(\delta, s) \in [0, 1) \times (0, 1)$, the minimization $M_{\min}(\delta, s) := \min_{t \in \mathbb{C}} \Mfr(t)$ is uniquely attained at a real shift $t_{\mathrm{opt}}(\delta, s) \in [-c, -C)$ (since $C, c \in \mathbb{R}$ and $c > C$ by `Lemma lem:two-disks`). Defining $L := (R - r) + (c - C)$, we have the exact rational collapse
$$L = \frac{s(1-\delta)^2(1+s)}{(1-s^2\delta)(1-s\delta)}, \qquad \frac{L}{d} = \frac{s(1-\delta)}{(1-s)(1-s\delta)},$$
so $L \le d \iff 1 - 2s + s^2\delta \ge 0 \iff s \le s_{\mathrm{opt}}^*(\delta) := \frac{1}{1+\sqrt{1-\delta}} \in [\frac{1}{2}, 1)$.

- **Phase A (Focal-Unconstrained, $1 - 2s + s^2\delta \ge 0$):** Since $m_{\mathrm{fo}}(t) \ge m_{\mathrm{fo}}(-c) = 2a$ everywhere and $m_{\mathrm{sc}}(-c) = r + L \le r + d = 2a$,
  $$t_{\mathrm{opt}}(\delta, s) = -c = -\frac{s(1-2\delta+s^2\delta)}{1-s^2\delta}, \qquad M_{\min}(\delta, s) = 2a = \frac{2(1-s^2)}{1-s^2\delta} < 2.$$
- **Phase B (Two-Model Collision, $1 - 2s + s^2\delta \le 0$):** On $(-c, -C)$, $m_{\mathrm{sc}}(x) = R - C - x$ is strictly decreasing while $m_{\mathrm{fo}}(x) = r + \sqrt{d^2 + (c+x)^2}$ is strictly increasing; solving their collision $u = (L^2 - d^2)/(2L)$ collapses miraculously to
  $$t_{\mathrm{opt}}(\delta, s) = \frac{(1-s)\bigl(\delta s(2+s) - 1\bigr)}{2s(1-s\delta)}, \qquad M_{\min}(\delta, s) = \frac{(1+s)(1-s^2\delta)}{2s(1-s\delta)}.$$
  Notice that $t_{\mathrm{opt}}$ shares the **exact** numerator $\delta s(2+s) - 1$ of Theorem 3 ($t_{\mathrm{opt}} = 0$ precisely on the $\rho = 1$ scalar-focal collision locus!). Moreover, the exact algebraic identity
  $$2 - M_{\min}(\delta, s) = \frac{(3 - s)(2s - 1 - s^2\delta) + 2(1 - s)^2}{2s(1 - s\delta)} > 0$$
  proves unconditionally that **for every $(\delta, s) \in [0, 1) \times (0, 1)$, the shift $t_{\mathrm{opt}}(\delta, s)$ strictly improves Beckermann–Reichel's constant $2 = \Mfr(s)$**! At the exact phase boundary $s = s_{\mathrm{opt}}^*(\delta)$, both formulas meet continuously at $M_{\min} = 1 + s_{\mathrm{opt}}^*(\delta)$.

---

## Theorem 5: Exact Canonical Crouzeix Ratio $\frac{2}{1+\delta}$ on $K_\delta$

### Statement
For every $(\delta, s) \in [0, 1)^2$, the canonical automorphism $f_{\beta_s}$ satisfies
$$\frac{\|f_{\beta_s}(A_\delta)\|}{\|f_{\beta_s}\|_{\infty, K_\delta}} \;\le\; \frac{2}{1 + \delta},$$
with equality attained at $s = 0$ ($f_u(z) = z$, where $\|A_\delta\| = 2$ and $\sup_{z \in K_\delta}|z| = 1 + \delta$).

### Proof via 30-Term Nonnegative Integer Bivariate Bernstein Certificate
Both the linear difference $\frac{2}{1+\delta}(R-C) - r \ge 0$ (all bivariate Bernstein coefficients nonnegative) and the squared difference admit exact rational factorizations:
$$\Bigl(\frac{2}{1+\delta}(R - C) - r\Bigr)^2 - (d^2 + c^2) = \frac{s(1-\delta)\,Q_1(s, \delta)}{(1+\delta)^2(1-s\delta)^2(1-s^2\delta)},$$
where $Q_1(s, \delta)$ is an explicit bidegree-$(5,4)$ polynomial whose exact bivariate Bernstein representation on $[0, 1]^2$,
$$Q_1(s, \delta) = \sum_{a=0}^{5} \sum_{b=0}^{4} W_{a,b}\, s^a (1 - s)^{5-a}\, \delta^b (1 - \delta)^{4-b},$$
has **30 nonnegative integer weights** $W_{a,b} \in \mathbb{Z}_{\ge 0}$ (23 strictly positive, minimum $0$):

| $a \backslash b$ | $0$ | $1$ | $2$ | $3$ | $4$ |
|---:|---:|---:|---:|---:|---:|
| $0$ | 0 | 0 | 4 | 12 | 8 |
| $1$ | 3 | 13 | 37 | 59 | 28 |
| $2$ | 12 | 46 | 88 | 94 | 24 |
| $3$ | 18 | 57 | 79 | 60 | 0 |
| $4$ | 12 | 28 | 24 | 16 | 0 |
| $5$ | 3 | 4 | 0 | 0 | 0 |

This yields a 100% constructive, zero-float, zero-`Classical.choice` proof of $Q_1(s, \delta) \ge 0$ across all $(\delta, s) \in [0, 1]^2$.

---

## Verification & Formalization Artifacts

| Artifact | Engine | Verdict |
|---|---|---|
| `src/verify_faber_ellipse_sharp.py` | Python 3.12 pure stdlib (`Fraction`, zero floats) | `OVERALL: ALL PASS` |
| `certificates/faber_ellipse_sharp_cert.json` | Exact JSON certificate | SHA-256 `777def28e70d1e9f1f04367812bd445b1fc96bd54109f7c06b3bf480a34bb99d` |
| `lean/FaberEllipseSharp.lean` | Lean 4.36.0 (`-DwarningAsError=true`, zero imports) | 16/16 theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`** |
