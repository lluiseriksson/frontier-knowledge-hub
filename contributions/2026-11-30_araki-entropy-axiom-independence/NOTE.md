# Complete 4-Way Axiom Independence, Asymmetric Separate-LSC Split, Perturbative Rényi Uniqueness ($\alpha = 1$), and Universal Separable Belavkin–Staszewski Superadditivity Failure for Longo's Axioms (`arXiv:2611.21549`)

- **Contribution ID:** `#24` (`OPP-2026-11-30-32`, resolving queued `OPP-19` link `arXiv:2611.21549`)
- **Date (UTC):** 2026-11-30
- **Author:** Lluis Eriksson (`editor@airr.science`, Östersund, Sweden)
- **Primary Source Upgraded:** Roberto Longo, *Axioms for relative entropy* ([`arXiv:2611.21549`](https://arxiv.org/abs/2611.21549), Nov 2026 — Theorem 1.1 & Alternative Theorem 5.2).
- **Bridged `lluiseriksson` Repositories:** `quantum-information-channels-geometry`, `infinite-magic-type-iii-scaling` (Contribution #12).
- **Verification Artifacts:**
  - Zero-float exact-$\mathbb{Q}$ verifier: [`src/verify_araki_axiom_independence.py`](src/verify_araki_axiom_independence.py) (`OVERALL: ALL PASS`, SHA-256 `d8cfbbb17deee9fd`).
  - Zero-dependency Lean 4.36.0 kernel: [`lean/ArakiAxiomIndependence.lean`](lean/ArakiAxiomIndependence.lean) (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary

Roberto Longo ([`arXiv:2611.21549`](https://arxiv.org/abs/2611.21549)) characterizes positive finite multiples $\lambda S_M$ of Araki relative entropy on **all** von Neumann algebras via four axioms — `(A1)` Monotonicity under normal UCP maps (DPI), `(A2)` Tensor additivity, `(A3)` Superadditivity for product second states, and `(A4)` Separate lower semicontinuity in the predual norm (both 1st and 2nd argument) — as well as an alternative 3-axiom characterization (`Theorem 5.2`: `(C1)` DPI + `(C2)` Conditional-expectation chain rule `(CE)` + `(C3)` Separate norm LSC). However, `arXiv:2611.21549` does not analyze the independence of `(A1)`–`(A4)` or `(C1)`–`(C3)`, the necessity of both halves of separate LSC, or the exact mechanism by which canonical quantum divergences (Rényi $D_\alpha$ for $\alpha \neq 1$, $D_{\max}$, and Belavkin–Staszewski $S_{\mathrm{BS}}$) fail `(A3)`.

We prove four sharp, self-contained theorems:

1. **Theorem 1 — Complete 4-Way Independence of Theorem 1.1 & 3-Way Independence of Theorem 5.2 (All Counterexamples Globally Defined on ALL von Neumann Algebras, Non-Degenerate, & Diagonal-Vanishing):**

| Dropped Axiom | Explicit Non-Araki Divergence on ALL vN Algebras $M$ | Preserved Axioms | Exact Minimal Violation Witness |
|---|---|---|---|
| **Drop `(A1)` / `(C1)` Monotonicity** | **Center-Enhanced Araki:** $D_M^{\mathrm{ctr}}(\varphi\|\psi) := S_M(\varphi\|\psi) + S_{Z(M)}(\varphi|_{Z(M)}\|\psi|_{Z(M)})$ | `(A2)`, `(A3)`, `(CE-tensor)`, **joint** `(A4)`, diag-0, finite iff $S_M < \infty$ (via Tomita Commutation $Z(M_1\bar\otimes M_2)=Z(M_1)\bar\otimes Z(M_2)$!) | Diagonal $\mathbb{C}^2 \hookrightarrow M_2(\mathbb{C})$: $D^{\mathrm{ctr}}_{\mathbb{C}^2}(\delta\|u) = 2\log 2 > \log 2 = D^{\mathrm{ctr}}_{M_2(\mathbb{C})}(\rho\|\sigma)$ |
| **Drop `(A2)` Tensor Additivity** | **Squared Araki:** $D_M^{\mathrm{sq}}(\varphi\|\psi) := S_M(\varphi\|\psi)^2$ | `(A1)`, `(A3)`, **joint** `(A4)`, diag-0 | $(\delta^{\otimes 2}, u^{\otimes 2})$: $4(\log 2)^2 > 2(\log 2)^2$ |
| **Drop `(A3)` Superadditivity / `(C2)` CE** | $D_{\max}$, **every** Petz/Sandwiched Rényi $D_\alpha$ ($\alpha \neq 1$), & **Belavkin–Staszewski** $S_{\mathrm{BS}}$ | `(A1)`, `(A2)`, **joint** `(A4)`, diag-0 | $\omega = (\frac{1}{2},\frac{1}{4},\frac{1}{4},0)$ ($\alpha \ge 2, \infty$); Pythagorean $\frac{1}{389}(15^2, 8^2, 8^2, 6^2)$ ($\alpha=\frac{1}{2}$); separable $t=14$ qubit ($S_{\mathrm{BS}}$) |
| **Drop `(A4)` / `(C3)` Separate LSC** | **Equal-Support Araki:** $D_M^{\mathrm{supp}}(\varphi\|\psi) := S_M(\varphi\|\psi)$ if $\operatorname{supp}(\varphi)=\operatorname{supp}(\psi)$ else $+\infty$ (plus **Dominated-Only** $D_M^{\mathrm{dom}}$ on $\ell^\infty(\mathbb{N})$) | `(A1)`, `(A2)`, `(A3)`, `(CE-tensor)`, **FULL 2ND-ARGUMENT LSC**, diag-0 | $\mathbb{C}^2$: $\varphi_k = (1-\frac{1}{k},\frac{1}{k}) \to \delta$ gives $D^{\mathrm{supp}}(\varphi_k\|u) \to \log 2 < +\infty = D^{\mathrm{supp}}(\delta\|u)$ |

2. **Theorem 2 — Sharp Asymmetric Split of Longo's Separate-LSC Axiom `(A4)`:**
   - **2nd-argument LSC alone is STRICTLY INSUFFICIENT** even on $\mathbb{C}^2$ (proved by $D_M^{\mathrm{supp}}$: whenever $\operatorname{supp}(\varphi)\lneqq\operatorname{supp}(\psi)$, pick nonzero $e \le \operatorname{supp}(\psi)\wedge\operatorname{supp}(\varphi)^\perp$; norm convergence $\psi_k\to\psi$ forces $\psi_k(e) > 0 = \varphi(e)$ for all large $k$, so $D^{\mathrm{supp}}(\varphi\|\psi_k) = +\infty = D^{\mathrm{supp}}(\varphi\|\psi)$ on EVERY von Neumann algebra!).
   - **1st-argument LSC alone IS SUFFICIENT on all finite-dimensional algebras, all dominated pairs, and all $S_M = +\infty$ pairs** (under `(A1)+(A2)+(A3)` + dominated non-degeneracy): Longo's coin-flip UCP map $T_t(x) = (1-t)x + t\varphi(x)1$ gives $D_M(\varphi\|\psi) \ge \lambda S_M(\varphi\|\psi_t) \to \lambda S_M(\varphi\|\psi)$ using `(A1)` alone, requiring **zero** 2nd-argument LSC on every finite-dimensional algebra!

3. **Theorem 3 — Exact Perturbative Uniqueness of $\alpha = 1$ Among ALL Rényi Divergences & Exact Integer Witnesses:**
   For any $p\neq r, q\neq s$ on $\mathbb{C}^2$ and zero-marginal correlation perturbation $\omega_\varepsilon = p\otimes q + \varepsilon\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$,
   $$\left.\frac{d}{d\varepsilon}\right|_{\varepsilon=0} D_\alpha(\omega_\varepsilon \| r\otimes s) = \frac{\alpha}{(\alpha-1)\,Q_\alpha(p\|r)Q_\alpha(q\|s)}\!\left(\left(\frac{p_0}{r_0}\right)^{\alpha-1}-\left(\frac{p_1}{r_1}\right)^{\alpha-1}\right)\!\left(\left(\frac{q_0}{s_0}\right)^{\alpha-1}-\left(\frac{q_1}{s_1}\right)^{\alpha-1}\right),$$
   which vanishes iff $\alpha = 1$ — proving that **every $\alpha > 1$ violates `(A3)` under weak negative correlation ($\varepsilon < 0$)** and **every $\alpha \in (0, 1)$ violates `(A3)` under weak positive correlation ($\varepsilon > 0$)**!
   - **Zero-float integer witnesses:**
     - All integer $\alpha \ge 2$ and $\alpha = \infty$ ($D_{\max}$): $\omega = (\frac{1}{2}, \frac{1}{4}, \frac{1}{4}, 0)$ vs $u\otimes u$ gives $8^\alpha + 2\cdot 4^\alpha < 9^\alpha + 2\cdot 3^\alpha + 1$ ($e^{D_2}=\frac{3}{2}<\frac{25}{16}$, $e^{D_{\max}}=2<\frac{9}{4}$).
     - $\alpha = \frac{1}{2}$ (Bhattacharyya / Petz / Sandwiched $D_{1/2}$): the Pythagorean positive-correlation witness $\omega = \frac{1}{389}\begin{pmatrix}15^2&8^2\\8^2&6^2\end{pmatrix}$ ($\omega_M=\omega_N=(\frac{17^2}{389},\frac{10^2}{389})$) certifies `(A3)` violation by the single integer inequality **$37^2 \cdot 389 = 532{,}541 > 531{,}441 = 27^4$**!

4. **Theorem 4 — Universal Separable Superadditivity Failure of Belavkin–Staszewski Relative Entropy $S_{\mathrm{BS}}$:**
   While $S_{\mathrm{BS}}$ equals KL on all commutative algebras and satisfies `(A3)` on **all classical–quantum (CQ) states** (by joint convexity), for **every** non-commuting full-rank qubit pair $(\rho_0, \sigma)$ ($A = \sigma^{-1/2}\rho_0\sigma^{-1/2}$ having eigenvalues $\lambda_2 > \lambda_1 > 0$, $t = \lambda_2/\lambda_1 > 1$) and traceless Hermitian $H$ with $z = \langle e_1|\sigma|e_2\rangle\langle e_2|\sigma^{-1/2}H\sigma^{-1/2}|e_1\rangle \neq 0$, the **separable** family $\omega_\varepsilon = \rho_0\otimes\rho_0 + \varepsilon(H\otimes H)$ satisfies the exact first-order Fréchet collapse
   $$\left.\frac{d}{d\varepsilon}\right|_{\varepsilon=0} \Bigl(S_{\mathrm{BS}}(\omega_\varepsilon \| \sigma\otimes\sigma) - 2 S_{\mathrm{BS}}(\rho_0\|\sigma)\Bigr) = -2 z^2 \left(\frac{t^2 + 4t + 1}{t^2 - 1}\ln t - 3\right) < 0,$$
   where $F(t) = (t^2+4t+1)\ln t - 3(t^2-1) > 0$ for **all** $t > 1$ because $F(1)=F'(1)=F''(1)=0$ and $F'''(t) = \frac{2(t-1)^2}{t^3} > 0$!
   - **Exact rational-eigenvalue witness:** $\sigma = \operatorname{diag}(\frac{1}{10},\frac{9}{10})$, $\rho_0 = \begin{pmatrix}1/2 & 5/18\\ 5/18 & 1/2\end{pmatrix}$, $H = Z$ gives $\lambda_1=\frac{10}{27}$, $\lambda_2=\frac{140}{27}$, **$t = 14$**, $z = -\frac{500}{1521}$, certified Fréchet derivative $< -\frac{9}{100} < 0$, and exact PPT/PSD separability at $\varepsilon = \frac{1}{100}$!

---

## Verification & Honest Scope

- **Zero-Float Exact Python Verifier (`verify_araki_axiom_independence.py`):** AST-audited zero floats / zero `/`. Certifies all integer Rényi $\alpha = 2..20$, Pythagorean $D_{1/2}$, exact $t = 14$ Belavkin–Staszewski collapse & PPT pivots, and equal-support stochastic preservation.
- **Zero-Dependency Lean 4.36.0 (`ArakiAxiomIndependence.lean`):** Compiles cleanly with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`.
- **Honest Scope:** Our counterexamples $D^{\mathrm{ctr}}, D^{\mathrm{sq}}, D_{\max}, D_\alpha, S_{\mathrm{BS}}, D^{\mathrm{supp}}, D^{\mathrm{dom}}$ are exact mathematical theorems complementing Longo's `arXiv:2611.21549`; full Tomita–Takesaki modular theory & $Z(M_1\bar\otimes M_2)=Z(M_1)\bar\otimes Z(M_2)$ are standard operator-algebra theorems cited in the text while all finite-dimensional algebraic, combinatorial, and Fréchet-collapse cores are formally proved in Lean 4.36.0.
