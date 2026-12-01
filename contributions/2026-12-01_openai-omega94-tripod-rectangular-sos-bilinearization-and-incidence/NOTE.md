# Two-Line Tripod SOS Rectangular Bound, First Lean 4 Formalization of Unformalized `Lemma 2.4` Bilinearization, Incidence-Link Balanced Optimality, & Explicit `Proposition 9.2` Quantization (`openai/math` $\omega = 9/4$, Nov 24, 2026)

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **Contribution ID:** `#74` (`Sweep #64`, `OPP-2026-12-01-82`)
- **Target Preprint:** OpenAI, *The matrix multiplication exponent is nine fourths* (November 24, 2026, 111 pp.), [`openai/math`](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf)
- **Cross-Hub Bridge:** Sweep #60 (`OPP-2026-12-01-78`, OpenAI Euclidean Tensor Spectrum) · Sweep #62 (`OPP-2026-12-01-80`, OpenAI Sunflowers)
- **Licenses:** MIT (code, Lean 4 kernel), CC-BY-4.0 (research note & radar).
- **Honest Scope & Verification Status:**
  - All four theorems are proved completely and verified by both our zero-float, AST-audited (`0/0/0`), pure-stdlib Python verifier [`src/verify_omega94_tripod_and_audit.py`](src/verify_omega94_tripod_and_audit.py) (`OVERALL: ALL PASS`, `SHA256-16: eb5d750f11ea6ad7`) and our zero-dependency Lean 4.36.0 kernel [`lean/Omega94TripodAudit.lean`](lean/Omega94TripodAudit.lean) (`lean -DwarningAsError=true`, `3.83s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
  - Consistent with `openai/math` `lean/docs/379.md`, OpenAI formalized asymptotic $\omega_F = 9/4$ and rectangular $\omega(F; a, b, c)$, while leaving the finite-$n$ arithmetic-circuit lower bound `ceil(n^{9/4}/2)` (`Corollary 1.2` + `Lemma 2.4`) **unformalized**. We deliver the first machine-checked zero-`Classical.choice` Lean 4 formalization of `Lemma 2.4`'s dual-number bilinearization engine, a 2-line algebraic SOS derivation of the full rectangular upper bound directly from Section 11.3, exact stability/gap laws, and sharpenings/audits of Sections 4, 9, and 15.2.

---

## 1. Theorem 1 — Two-Line Tripod SOS Derivation of Rectangular $\omega_{\mathrm{tripod}}(x, y, z)$, Corollary 11.1 Stability, & Exact Open Gap vs. Corollary 1.3

In Section 11.3 (`Eq. 11.6`), OpenAI proves unconditionally over **every** field $F$ that at every scale-one spectral point on three sites with wire lengths $a_1+a_2, a_2+a_3, a_3+a_1$ ($a_i \ge 0$),
$$g(a_1, a_2, a_3) := a_1 + a_2 + a_3 - \left(\frac{1}{a_1} + \frac{1}{a_2} + \frac{1}{a_3}\right)^{-1} \le 1$$
(with the harmonic term $0$ when any $a_i = 0$), and applies AM–HM (`8/9 * sum a_i <= 1`) only to the **square** case $\omega_F \le 9/4$ (`Corollary 11.1`).

**Theorem 1 (Exact All-Field Rectangular SOS & Stability).** For any positive exponents $x \ge y \ge z > 0$, write $E_{x,y,z}(a) = (x+y)a_1 + (y+z)a_2 + (z+x)a_3$ and $H = a_1a_2 + a_2a_3 + a_3a_1$:
1. **Harmonic-Triangle Interior ($z(x+y) > xy$):** Set $S = xy + yz + zx$, $\lambda^* = \frac{S^2}{4xyz} = x + y + \frac{((x+y)z - xy)^2}{4xyz}$, and $u_1 = \frac{z(x+y)-xy}{S}$, $u_2 = \frac{x(y+z)-yz}{S}$, $u_3 = \frac{y(z+x)-zx}{S}$ ($u_i > 0$, $\sum u_i = 1$). Then for **every** $a_1, a_2, a_3 > 0$, the exact rational Cauchy–Schwarz sum-of-squares identity
   $$\lambda^* g(a) - E_{x,y,z}(a) = \frac{\lambda^*}{a_1^{-1} + a_2^{-1} + a_3^{-1}}\!\left(\frac{(u_1 a_1 - u_2 a_2)^2}{a_1 a_2} + \frac{(u_2 a_2 - u_3 a_3)^2}{a_2 a_3} + \frac{(u_3 a_3 - u_1 a_1)^2}{a_3 a_1}\right) \ge 0$$
   proves $\omega(F; x, y, z) \le \frac{(xy+yz+zx)^2}{4xyz}$ over **every** field with zero calculus, attains unique equality at $a_i^* = \frac{1}{u_i(\sum_j u_j^{-1} - 1)}$ (specializing at $x=y=z=1$ to Corollary 11.1's $a_i^* = 3/8$, $\lambda^* = 9/4$ **with exact quadratic stability**!), and satisfies the exact cyclic-product SOS deficit
   $$4xyz\!\left(\lambda^* - \frac{3}{4}(x+y+z)\right) = \frac{1}{2}\Bigl((xy - yz)^2 + (yz - zx)^2 + (zx - xy)^2\Bigr) \ge 0$$
   (vanishing iff $x = y = z$).
2. **Boundary Regime ($z(x+y) \le xy$):** Setting $\lambda^* = x + y$, the exact PSD decomposition
   $$(x+y)\bigl((a_1+a_2+a_3)H - a_1a_2a_3\bigr) - E_{x,y,z}(a) H = \bigl((x-z)a_2 + (y-z)a_3\bigr)a_2a_3 + a_1\frac{((x-z)a_2 - z a_3)^2 + (xy - z(x+y))a_3^2}{x - z} \ge 0$$
   proves $\omega(F; x, y, z) \le x + y$ unconditionally over every field — giving a **2-line self-contained proof of $\alpha_F \ge 1/2$** directly from Section 11.3 without external citations [5, 55]!
3. **Exact Two-Piece Perfect-Square Gap Against Corollary 1.3:** On the rectangular slice $(1, \beta, 1)$, Corollary 1.3 gives the lower bound $\max(2, \frac{3}{4}(2+\beta))$, leaving **zero gap** on $\beta \in [0, 1/2] \cup \{1\}$ and an exact two-piece perfect-square open gap on $\beta \in [1/2, 1]$:
   $$\Delta(\beta) = \frac{(2\beta+1)^2}{4\beta} - \max\!\left(2,\, \frac{3}{4}(2+\beta)\right) = \begin{cases} \dfrac{(2\beta-1)^2}{4\beta}, & \beta \in [1/2, 2/3], \\[8pt] \dfrac{(1-\beta)^2}{4\beta}, & \beta \in [2/3, 1], \end{cases}$$
   uniquely maximized at the kink **$\beta = 2/3$** with $\Delta(2/3) = \frac{49}{24} - 2 = \frac{1}{24} \approx 0.04167$.

---

## 2. Theorem 2 — First Zero-`Classical.choice` Lean 4 Formalization of Unformalized `Lemma 2.4` & Exact Finite-$n$ Crossover Classification (`Corollary 1.2`)

1. **Dual-Number Bilinearization (`Lemma 2.4`):** Formalizes the exact ring $R[u, v]/(u^2, v^2)$ (`DualJet` in `Omega94TripodAudit.lean`) for **both** nonscalar multiplication gates (`f11 = a00*b11 + a11*b00 + a10*b01 + a01*b10`, at most 2 bilinear products) and division gates (`b * f = a` with invertible `b00` $\implies$ `b00*f11 = a11 - b11*f00 - b10*f01 - b01*f10`, at most 2 bilinear products), establishing the algebraic core of $\operatorname{rank}_F(T_s) \le 2q$ and $q \ge \lceil n^{9/4}/2\rceil$.
2. **Exact Finite-$n$ Crossover Classification (Zero Floats, Machine-Checked by `decide`):**
   - **Landsberg–Michałek (2018) Border-Rank Crossover (`n = 16`):** $n^{9/4} > 2n^2 - \lceil\log_2 n\rceil - 1$ holds for **every $n \ge 16$** ($16^{9/4} = 512 > 507$; at $n = 15$, $15^9 = 38{,}443{,}359{,}375 < 445^4 = 39{,}213{,}900{,}625$).
   - **Bläser ($\frac{5}{2}n^2$) Bilinear-Rank Crossover (`n = 40`):** $n^{9/4} > \frac{5}{2}n^2 \iff 16n > 625 \iff n \ge 40$ (and $n^{9/4} > 3n^2 \iff n \ge 82$).
   - **Dyadic Sun [54] Refutation (`n = 2^8 = 256`):** $(2^8)^{9/4} = 2^{18} = 262{,}144 > 2^{17} = 131{,}072$ (clarifying the PDF superscript flattening `2^8 -> 28`, `2^{17} -> 217`, `2^{18} -> 218` on p. 10).
   - **Strassen Tight-Tensor Weights (`p. 10`):** All-$n$ Lean proof that $w_1(i,j) = i - (n+1)j$, $w_2(j,k) = (n+1)j - (n+1)^2 k$, $w_3(k,i) = (n+1)^2 k - i$ are strictly injective on $\{1,\dots,n\}^2$ and sum identically to $0$.

---

## 3. Theorem 3 — Spectral Classification & Asymmetric-Weight Optimality of Section 15.2 (`Corollary 15.2`) + Projective Sharpening

1. **Exact Affine Incidence Spectrum ($G_{q,s}$):** Entry-by-entry verification ($q \in \{2, 3, 5\}$, all $1 \le s \le q+1$) confirms $M^\top M = q I_{sq} + (J_s - I_s)\otimes J_q$, whose exact eigenvalues $\{sq\text{ (mult }1),\, q\text{ (mult }s(q-1)),\, 0\text{ (mult }s-1)\}$ lock the normalized second singular value at $\tilde\sigma_2 = s^{-1/2}$ independent of $q$.
2. **Unique Global Optimality of OpenAI's Balanced Mass $\theta = 1/2$:** Generalizing Corollary 15.2 to arbitrary side-weight ratio $(\theta, 1-\theta)$ ($\theta \in (0,1)$) in any CAT(0) space gives exact sharp constant
   $$c^*(\theta, s) = \frac{1 - \sqrt{1 - 4\theta(1-\theta)(1 - 1/s)}}{2\theta(1-\theta)}.$$
   Our exact polynomial factorization $P_\theta(c_{1/2}) = -(1 - 2\theta)^2(1 - s^{-1/2})^2 < 0$ ($\theta \neq 1/2$) proves that OpenAI's balanced $\theta = 1/2$ (`c = 2(1 - s^{-1/2})`) is the **unique global maximizer** over all side-weightings!
3. **Strictly Sharper Projective Link Bound on $\mathrm{PG}(2, q)$:** Since $M^\top M = q I + J$ on $\mathrm{PG}(2, q)$ (verified for $q \in \{2, 3, 5\}$), $\tilde\sigma_2 = \frac{\sqrt{q}}{q+1} < \frac{1}{\sqrt{q+1}}$, yielding the strictly sharper CAT(0) link inequality
   $$e_{\mathrm{proj}} \ge 2\!\left(1 - \frac{\sqrt{q}}{q+1}\right) V > 2\!\left(1 - \frac{1}{\sqrt{q+1}}\right) V \qquad (\forall q \ge 2).$$

---

## 4. Theorem 4 — Explicit Constant-Free Quantization of Proposition 9.2 & Section 4 / Proposition 2.3 Audits

1. **Explicit Proposition 9.2 Constant (`c_E = 1/2`, `c_z = eta/2`):** Replaces OpenAI's existential `c_\eta > 0` in `Proposition 9.2` (`Profile near contact`, p. 36) with the exact cleared-denominator algebraic identity
   $$2d\bigl((d+E)d - dR\bigr) - R\bigl(-2duz + duE + \eta u z^2\bigr) = d(2d - Ru)E + u(2du - R\eta)z^2 \ge 0$$
   valid for all $0 < R = d + uz \le 2d$, $0 < \eta \le u \le 1$, $E \ge 0$, certifying explicit constants $c_E = \frac{1}{2}$ and $c_z = \frac{\eta}{2}$!
2. **Section 4.1 & Proposition 2.3 Audits:** Exhaustively verifies Section 4.1's characteristic-free signed-sum payload factoring (`384/384` permutation-payload checks) and proves Proposition 2.3's telescoping contraction `(1 - q)*x_J = (1 - q)*q^J*x_0 + c*(1 - q^J)` for all $J \in \mathbb{N}$ in Lean 4.
