# Counting Primitive Extensions in a Rational Polytope (`arXiv:2612.02215`): Refutation of Lemma 9 & Theorem 2, Exact Repaired Möbius–Ehrhart Envelope, and Section 7 Repairs

- **Original Paper:** Maxwell Forst, *"Counting the number of primitive extensions in a rational polytope"*, [arXiv:2612.02215](https://arxiv.org/abs/2612.02215) (2026).
- **Author Attribution & Provenance:** The rational-polytope primitive-extension asymptotic framework (Theorems 1 and 3, quasi-primitive simplex triangulation, and Möbius–Ehrhart reduction) is due to **Maxwell Forst** (`arXiv:2612.02215`). The explicit pure-$\mathbb{Z}/\mathbb{Q}$ refutations of Lemma 9 (`zeta_lem`) and Theorem 2 (`main2`), the diagnosis of the five Appendix A errors, the exact repaired Möbius–Ehrhart envelope theorem, the Section 7 $\zeta(n-k)$ proof-text audit, and the Lean 4 formalizations below are independent verified contributions by **Lluis Eriksson** (`editor@airr.science`).
- **Verification Artifacts:**
  - Pure-stdlib zero-float verifier: [verify_mobius_ehrhart_repair.py](src/verify_mobius_ehrhart_repair.py) (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 490602e3c2968c90`, `OVERALL: ALL PASS`)
  - Formal proof: [MobiusEhrhartRepair.lean](lean/MobiusEhrhartRepair.lean) (Lean 4.36.0 `-DwarningAsError=true`, **5/5 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, **`2` zero-axiom theorems** verified via `#print axioms`)
- **Licenses:** Code & Lean 4 formalization under MIT; exposition under CC-BY-4.0.

---

## 1. Original Author's Results (`arXiv:2612.02215`)

Maxwell Forst proves asymptotic formulas $R_{\mathcal{P}}(t) = \frac{\mathrm{Vol}(\mathcal{P})}{\zeta(n)} t^n + O(t^{n-1}) + O(t\ln t)$ (Theorem 1) and $R_{S, \mathcal{P}}(t) = \frac{\mathrm{Vol}(\mathcal{P})}{\zeta(n-k)} t^n + O(t^{n-1}) + O(t\ln t)$ for primitive $k$-sets with $k < n-1$ (Theorem 3), and states explicit finite-$t$ upper/lower bounds for primitive polytopes (Theorem 2) derived from Lemma 9 (`zeta_lem`, Appendix A).

## 2. Our Verified Refutations & Exact Repaired Envelope Theorem

1. **Exact Diagnosis & Refutation of Lemma 9 (`zeta_lem`) and Appendix A (Zero-Axiom Lean 4 `appendixA_line16_refuted`, `lemma9_unconditional_refutations`):**
   - **Root Cause:** Appendix A lines 16 & 24 apply $\lfloor t/d \rfloor^n \le (t/d)^n$ and $\lfloor t/d \rfloor^n \ge ((t-d+1)/d)^n$ inside $\sum_{d=1}^t \mu(d)(\cdots)$, **ignoring that $\mu(d) = -1$ reverses inequalities** (already refuted at $t = 3, n = 2$: $7 > 23/4$). Four further errors compound this: line 19 writes $(n-1)t$ instead of $\frac{t}{n-1} = t^n \int_t^\infty x^{-n}\,dx$; line 27 drops the factor $(t+1)$ from $n(t+1)(1+\ln t)$; lines 33–34 drop $(t+1)$ and invert $\frac{1}{n-k-1}$; and line 38 multiplies a lower bound by $(-1)^k$ for odd $k$.
   - **Minimal Unconditional Pure-$\mathbb{Q}$ & Zero-Axiom Lean 4 Counterexamples to Lemma 9's Claimed Upper Bound $\sum_{\ell=1}^t \mu(\ell)\lfloor t/\ell \rfloor^n \le \frac{t^n}{\zeta(n)} + (n-1)t$:**
     - **$n = 2, t = 19$:** $S_2(19) = 239 > 19^2/\zeta(2) + 19 \approx 238.46$ (proved zero-axiom in Lean 4 using only the first 40 terms + $1/41$ integral tail of $\zeta(2)$!).
     - **$n = 3, t = 5$:** $S_3(5) = 115 > 5^3/\zeta(3) + 10 \approx 113.99$ (proved zero-axiom in Lean 4 using only the first 8 terms of $\zeta(3)$!). By $t = 199$, excess exceeds $+22{,}506$, growing as $\Theta(t^2)$.
     - **$n = 4, t = 5$:** $S_4(5) = 607 > 5^4/\zeta(4) + 15 \approx 592.46$ (proved zero-axiom in Lean 4 using only the first 4 terms of $\zeta(4)$!). By $t = 197$, excess exceeds $+2{,}637{,}313$, growing as $\Theta(t^3)$.

2. **Explicit Refutation of Theorem 2 (`main2`) on Primitive 4-Box $\mathcal{B}_4 = [-1,1]^4$:**
   - The intended upper bound fails at **$t = 5$** on $\mathcal{B}_4$; even WITH line 101's inflated extra-$t$ typo ($t^2 \sum_{d=2}^n a_d(d-1)$), the true $\Theta(t^3)$ oscillation violates the written upper bound already at **$t = 23$**!

3. **Exact Repaired Möbius–Ehrhart Envelope Theorem (Valid for ALL $n \ge 2, t \ge 1$; Lean 4 `diff_of_powers_upper`, `mobius_weight_envelope`):**
   - Applying the triangle inequality $|\mu(\ell)| \le 1$ to the truncation tail ($\le \frac{t}{n-1}$) and to the fractional-part differences $0 \le (t/\ell)^n - \lfloor t/\ell \rfloor^n \le (t/\ell)^n - (t/\ell - 1)^n$ (zero at $\ell = 1$!) proves unconditionally for all $n \ge 2, t \ge 1$:
     $$\left|\sum_{\ell=1}^t \mu(\ell)\left\lfloor \frac{t}{\ell}\right\rfloor^n - \frac{t^n}{\zeta(n)}\right| \le \frac{t}{n-1} + \sum_{\ell=2}^t \left(\left(\frac{t}{\ell}\right)^n - \left(\frac{t}{\ell} - 1\right)^n\right) \le \begin{cases} t + 2t(H_t - 1), & n = 2, \\ \frac{t}{n-1} + \frac{n}{n-2} t^{n-1}, & n \ge 3. \end{cases}$$
   - This immediately restores Theorem 1 (asymptotics $O(t^{n-1}) + O(t\ln t)$) AND yields rigorous finite-$t$ upper and lower envelopes for Theorem 2 on every primitive polytope (verified across 320 $(n, t)$ pairs in pure $\mathbb{Q}$).

4. **Section 7 Proof-Text Repairs for Theorem 3 (`main3`):**
   - Lines 1256, 1261, 1262 write $\zeta(n)$ instead of Theorem 3's stated $\zeta(n-k)$ (confirmed by exact count on $\mathcal{B}_3, k=1$, where empirical density matches $8/\zeta(2) \approx 4.86$, not $8/\zeta(3) \approx 6.66$), and line 1291 writes $(A^T B)^{-1} B^T$ with $+\mathbf{b}_n$ twice instead of $(A^T A)^{-1} A^T$ with $-\mathbf{b}_n$.
