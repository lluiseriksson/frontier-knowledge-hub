# Sweep #4676 — Lambert Series of $\log^k(n)$, Zeta Moments & Mittag-Leffler $E_{2,b}(z)$: 4 Errata & Universal Formalization (`arXiv:2612.05967`) — **5,000th Lean 4 Theorem Milestone (Cycle #302)**

- **Date:** 2026-12-04
- **Paper:** Shashank Chorge, Atul Dixit & Gaurav Kumar, *An inversion formula for the Lambert series of $\log^k(n)$, a mean-value theorem, and the Mittag-Leffler function $E_{2,b}(z)$*, `arXiv:2612.05967` (`math.NT`)
- **Contribution:** [#4574 — `contributions/2026-12-04_lambert_logk_inversion/NOTE.md`](../contributions/2026-12-04_lambert_logk_inversion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4699` | **Lemma ID:** `LEM-2026-12-04-333315662`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`145 ms`, SHA-256 `418975c6ca224349ed9ed76d4ee999c421fbd68b8b1e6164deec04f746dc4a3e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Finding F1 — Triple Dominated-Convergence Failure & Complete Split Repair in Theorem 3.2 (`GenMonthlyProb`, lines 468–490) (`T1`–`T7`):**
   - Exact algebraic 2nd derivative on line 469 is right (`T1`), but the claimed dominating bound $|f_j''(t)(1-\cos(wt))| \le C t^{1+2\epsilon}/(t^2+4\pi^2 m^2)^2$ fails by $\Theta(m^2)$ as $m \to \infty$ for all $j \ge 1$ (`T2`–`T3`), fails as $t \to 0^+$ for all $j \ge 1$ and every $\epsilon > 0$ (`T4`), and line 489's series $\sum m^{-(2-2\epsilon)}$ converges iff $0 < \epsilon < 1/2$ (`T5`: exact dichotomy + constructive dyadic harmonic lower bound $H(2^r) \ge 1 + r/2$).
   - Complete constructive repair via universal envelope $|f_j''(t)| \le (j(j-1)|\log t|^{j-2} + 3j|\log t|^{j-1} + 6|\log t|^j)/(t(t^2+a^2))$ (`T6`), split on $(0,1]$ (moments $r!/2^{r+1}$ + telescoping $\sum m^{-2} \le 2 - 1/N$, `T7`) and $[1,\infty)$ ($0 < \epsilon < 1/2$).
2. **Finding F2 — Sign Error & Repair in Corollary 5.3 (`ldsi`, eq. (5.10), line 936) (`T8`):** Exact elimination of $\mathscr{B}_k(w) = -2 S_k$ yields $L_k = (-2)^k S_k - (-2)^{k-2}/(iw)\Delta_k$ (**MINUS**, not **PLUS** as printed on line 936; discrepancy $+\pi/w$ at $k=1$ for all $w > 0$, $-4\pi\log(w)/w$ at $k=2$ for all $w \ne 1$).
3. **Finding F3 — Factor-of-$(-2)$ Error in Remark after Corollary 9.4 (line 1527) (`T9`):** Lemma 9.3 at $w=1, j=0$ gives $L_0 = \psi(i)+\psi(-i)$, NOT $-\frac{1}{2}(\psi(i)+\psi(-i))$ (off by factor $-2$ from [DGKM, Thm 3.5] at $u=2\pi$).
4. **Finding F4 — Line 1450 Exponent Typo `^k -> ^n` in Theorem 9.2 (`MG_der`) (`T10`):** Fixing unbound `^k` to `^n` restores exact 6-term binomial cancellation over any `CommRing R`.
5. **Universal Algebraic Core (`T11`–`T20`):** Proposition 5.1 Ishibashi inverse matrices $AB=BA=I$, eq. (5.2)/(5.3) equivalence, Cor 5.2 & Cor 8.2 duality, Lemma 6.1 Stirling first-kind shift identity for all $m, \ell$, Thm 6.2 double binomial collapse, Cor 1.4 iterated zeta-moment recurrence closed form, Section 8 Kölbig recurrence $G_j = B_j$ (Complete Bell polynomials) in any `DiffCommRing`, Section 9 Greynat–Sesma Pochhammer partial fractions, and Cor 9.4 trig reductions.
