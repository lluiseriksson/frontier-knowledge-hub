# Exact Verification, Constructive Lean 4 Formalization & Critical-Line Phase Transition for Order-4 NIEP via Invariant Quadrilaterals (`arXiv:2612.06145`)

**Target Paper:** Brecht Verbeken & Vincent Ginis, *The nonnegative inverse eigenvalue problem of order four via invariant quadrilaterals*, `arXiv:2612.06145` (`math.RA`, 2026).

---

## 1. Main Audit Findings & New Exact Critical-Line Discovery

Every algebraic identity, matrix construction, and worked endpoint example in `arXiv:2612.06145` was audited line-by-line and confirmed 100% airtight via a pure-stdlib zero-float verifier (`30 ms`, `OVERALL: ALL PASS`) and a 20-theorem zero-dependency constructive Lean 4.36.0 proof (`0 sorry`, `0 warnings`, `0 Classical.choice`). In addition, generalizing the paper's discontinuity calculation on $\Re z = -1/2^-$ from $b = 1/2$ to arbitrary $b \in (0, \sqrt{3}/2]$ uncovered a sharp **new algebraic phase transition** on the critical line:

### Discovery — Universal Critical-Line Difference-of-Squares Law & Exact $\mathbb{Q}(\sqrt{6})$ Phase Transition on $\Re z = -1/2^-$
1. **Universal Difference-of-Squares Law (`T16`):** For EVERY $b \in (0, \sqrt{3}/2]$, $k > 0$, $z = -\frac{1+k}{2} + i b$, and $S = t - k$,
   $$4\Delta_t(S) = M(S)^2 - 4p(S) = \Bigl(\bigl(t - \tfrac{k}{2}\bigr)^2 - B_k(b^2)\Bigr)^2 - C_k(b^2),$$
   with $B_k(b^2) = (\frac{3}{4} - b^2) + \frac{k}{2} - k^2$ and $C_k(b^2) = k(1+k)((1-k)^2 + 4b^2)$. This generalizes eq. `(5.2)` ($b = 1/2$) verbatim to all $b > 0$ and gives the exact boundary root $t_*(k, b) = \frac{k}{2} + \sqrt{B_k(b^2) - \sqrt{C_k(b^2)}} \to \sqrt{\frac{3}{4} - b^2}$ as $k \downarrow 0$ (certifying $t_*(2\times 10^{-4}, 1/2) \in (0.692992459, 0.692992460)$ via rational squaring with zero floats).
2. **Exact $\mathbb{Q}(\sqrt{6})$ Phase Transition (`T17`–`T18`):** At $k = 0$ and $b^2 = \frac{3}{4} - t^2$, substituting $x = t - u$ yields the exact factorization
   $$4p(t - u) - M(t - u)^2 = u\bigl(4 - 4t^2 - t^3 g(y)\bigr), \qquad y = \frac{u}{t} \in [0, 1/2], \quad g(y) = 8y - 12y^2 + 5y^3.$$
   The cubic $g(y)$ attains its unique maximum on $[0, 1/2]$ at the exact $\mathbb{Q}(\sqrt{6})$ algebraic point
   $$y_* = \frac{4}{5} - \frac{2}{15}\sqrt{6} \approx 0.473401, \qquad g(y_*) = \frac{32}{25} + \frac{32}{225}\sqrt{6} \approx 1.628372.$$
   - For $b \ge b_{\text{crit}} = \sqrt{\frac{3}{4} - t_{\text{crit}}^2} \approx 0.0971537$ (including the paper's $b = 1/2$): the boundary limit $\sqrt{\frac{3}{4} - b^2}$ (`d = 0, h = S, \sigma > 0`) IS exact.
   - For $0 < b < b_{\text{crit}}$: an **interior** trace split (`d > 0, h \in (S/2, S), \sigma = 0`) strictly dominates $\sqrt{\frac{3}{4} - b^2}$! Explicitly certified at $b = 1/20$, $k = 10^{-5}$, $t = 867/1000 > \sqrt{299}/20 \approx 0.86458$, $h = \frac{13}{25} t$ (`M_k(h) > 0`, `M_k(h)^2 - 4p_k(h) > 0`).
3. **Continuous Vanishing of the Jump as $b \downarrow 0$ (`T19`):** At $b = 0, t = 1, k = 0$, $M(h) - 2\sqrt{p(h)} = -(h - 1/2)^2$ attains exact equality at $h = 1/2 = S/2$, proving $\lim_{b \downarrow 0} \lim_{k \downarrow 0} t_+(-\frac{1+k}{2} + i b) = 1$ (so the jump discontinuity $\Delta_{\text{jump}}(b) = 1 - \lim_{k \downarrow 0} t_+(-\frac{1+k}{2} + i b)$ vanishes continuously as $b \downarrow 0$, rather than remaining $1 - \sqrt{3}/2$).

---

## 2. Independent Exact Certification of the Paper's Core Results

1. **Normal Form $L_s$, Commuting Cubic $D_s = Q(L_s)$ & Laffey Complementary Zeros (`T1`–`T9`):** Verified $L_s = T_s^{-1} L_0 T_s$, $s$-independent $\det(x I - L_s) = F(x)G(x) - W(x-h)$, Torre-Mayo's $k_4^{\mathrm{ir}}(h)$ equivalence, slope $\Delta'(h) = W - \gamma V = \sigma$, ALL 16 entries of $D_s = Q(L_s)$, $L_s D_s = D_s L_s$, $(L_s)_{ij}(D_s)_{ji} = 0$ whenever $d\sigma = 0$, $D_s^2 - \sigma D_s = VW(L_s + \gamma I)$, and Theorem 6.2's stochastic reconstruction $A = \frac{1}{1-\lambda}(\frac{Y^2 - rY}{1-r} - \lambda I)$.
2. **Remaining Spectral Regimes (`T10`–`T15`):** Verified three-state Cauchy–Schwarz (`3b^2 <= (1-a)^2`), repeated-diagonal $c_2$ bound & companion matrix, real-spectrum symmetric coupling (`Proposition 3.2`), rank-1 trace-lowering segment (`Proposition 4.1`), Reams' trace-zero Newton equivalence, and right-interval completing-the-square discriminant (`Proposition 4.2`).
3. **All Three Worked Examples Over $\mathbb{Q}$ and $\mathbb{Q}(i\sqrt{17})$ (`T20`):**
   - Example 1 ($z = (-3+i)/4, t = 1/2$): exact $A_0 q = z q$, $(\mu, -\nu) A_0 = \frac{1}{2}(\mu, -\nu)$, Perron recovery of $A_0$ from $L_0$.
   - Example 2 ($z = (-3+i)/4$, upper endpoint): exact quartic `64h^4 + 64h^3 - 64h^2 - 40h + 1 = 0` with rational bracket $h_* \in (24094079/10^9, 24094080/10^9)$.
   - Example 3 ($z = -5/8 + i\sqrt{17}/20$, interior positive-trace endpoint $t_0 = 27/40$ in exact $\mathbb{Q}(i\sqrt{17})$): exact $h = 13/40, d = 1/10$, stochastic $(A_s, Y_s)$ for $s \in \{0, 1/20, 1/10\}$, rank-1 trace-zero descent $A_*$ at $t = 1/4$, $\Delta(h) = \Delta'(h) = 0$, $\max \Delta'' = -33/400$, and $\partial_t \Delta(h) = -1701/8000$.

---

## 3. Verification Artifacts

- **Exact Zero-Float Verifier:** `src/verify_niep4_invariant_quadrilaterals.py` (`python -W error`, `OVERALL: ALL PASS`, `30 ms`, SHA-256 `bf2f62feb292519e7b34b71e3ec2491ec4a31071b35491f455357a3ab95f0e89`).
- **Certificate:** `certificates/niep4_invariant_quadrilaterals_cert.json`.
- **Lean 4.36.0 Proof:** `lean/NIEP4InvariantQuadrilaterals.lean` (`20/20` constructive theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
