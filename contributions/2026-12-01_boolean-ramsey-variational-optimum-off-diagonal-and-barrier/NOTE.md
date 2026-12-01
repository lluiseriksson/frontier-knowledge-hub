# Exact Variational Supremum, $3{,}893\times$ Constant Upgrade, Off-Diagonal $R(\mathcal{B}_m, \mathcal{B}_n)$, and Log-Exponent Barrier for Boolean Ramsey Numbers (`arXiv:2611.37436`)

**Target preprint:** K. Gajdzica, J. Hodor, and P. Micek, *Diagonal Boolean Ramsey numbers are superlinear*, `arXiv:2611.37436` (Nov 2026).  
**Author:** Lluis Eriksson (`editor@airr.science`) — CC-BY-4.0 (note), MIT (code & Lean 4).

---

## Summary of Strengthenings

`arXiv:2611.37436` established the first superlinear lower bound on the diagonal Boolean Ramsey number, $R(n) > 2^{-13}(n/\ln n)^{3/2}$ (`Theorem 1`, asymptotic prefactor $1/4096$), via a Poisson-transversal random $2$-coloring satisfying properties `(p1)–(p3)`, and explicitly noted that *"we did not try to optimize the polylogarithmic function, nor the multiplicative constant in front of it."*

We completely resolve the optimization problem of the `(p1)–(p3)` framework, generalize it to off-diagonal Boolean Ramsey numbers $R(\mathcal{B}_m, \mathcal{B}_n)$, and prove an exact variational barrier explaining why $(\ln n)^{-3/2}$ cannot be improved within this framework:

1. **Exact Variational Supremum & $3{,}893\times$ Diagonal Constant Upgrade:**
   Replacing four sources of slack in `Claims 1–3`:
   - Markov's inequality ($\gamma = 1/4, c_p = 1/64$, product $c_p\gamma = 1/256$) $\to$ **exact Poisson Chernoff** ($\Pr(U_i > r) \le e^{-r I(\theta)}$ for $\theta = \gamma e^{c_p} < 1$, optimizing $c_p\gamma \le c_p e^{-c_p} \le 1/e$ uniquely at $c_p = 1, \gamma = e^{-1}$ — a **$94.1\times$** jump);
   - Crude $\binom{|A|}{d} \ge (|A|/d)^d$ and $n^4$ overshoot in `Claim 2` $\to$ **Stirling's bound** $\binom{|A|}{d} \ge \frac{1-o(1)}{\sqrt{2\pi d}}(e|A|/d)^d$ and exact threshold $d\ln(e\alpha_b x/d) > \ln n$;
   - Crude $2\times$ halving $rk/4 \to rk/8$ in `Claim 3` (`eq:chain-exponent`) $\to$ exact $k\ln(2NT) = O(n) = o(rk)$ absorption;
   - Symmetric $\alpha_r = \alpha_b = 1/2$ $\to$ optimal asymmetric reserve fractions $(\alpha_r, \alpha_b)$.

   Parameterizing $u = \frac{e\alpha_b\tilde{x}}{\tilde{d}} > 1$ (with $np = \tilde{x}\ln n$, $d = \tilde{d}\ln n$), the two factors of $e$ from $c_p\gamma \le 1/e$ and Stirling's $e^d$ **cancel identically**, yielding the exact diagonal variational objective
   $$C^2(\alpha_b, u) = 2\alpha_b(1-\alpha_b)\left(1 - \frac{e\alpha_b\ln u}{2u}\right)\frac{(\ln u)^2}{u}.$$
   - **Exact diagonal supremum** (rigorously bracketed over all $(0,1) \times (1, \infty)$ by exact-$\mathbb{Q}$ interval enclosure):
     $$C^* \in (0.47528,\; 0.47529) \qquad (\alpha_b^* \approx 0.4520,\; u^* \approx 9.130),$$
     which is **`3,893.5×` larger** than `Theorem 1`'s $2^{-13} = 1/8192$ (and **`1,946.8×` larger** than the paper's asymptotic $1/4096$).
   - **Closed-form benchmark** at $(\alpha_b = 1/2, u = e^2)$: $C_0 = \frac{\sqrt{2}}{e}\sqrt{1 - \frac{1}{2e}} \in (0.46998, 0.46999)$ (`3,850×`).
   - **Pure-rational strict-margin certificate** ($c_p = 1$, $\gamma = 9/25$, $\alpha_b = 1/2$, $\alpha_r = 1/5$, $\tilde{d} = 1/2$, $\tilde{x} = 11/4$): satisfies $\gamma e < 0.979 < 1$ (Poisson Chernoff decay rate $I(9e/25) > 2.3 \times 10^{-4} > 0$), $\alpha_r \tilde{x} = 11/20 > 1/2$, $\frac{1}{2}(1+\ln(11/4)) > 1.005 > 1$, and $C_{\mathrm{rat}} = \sqrt{288/1375} > \frac{9}{20} = 0.45$, yielding for all sufficiently large $n$:
     $$R(n) > \frac{9}{20}\left(\frac{n}{\ln n}\right)^{3/2} \qquad \left(\text{exact } 3{,}686.4\times \text{ over } 2^{-13};\; > 96.2\% \text{ of ceiling } C^*\right).$$

2. **Exact Off-Diagonal Superlinear Boolean Ramsey Lower Bound $R(\mathcal{B}_m, \mathcal{B}_n)$:**
   Orienting red to rule out $\mathcal{B}_m$ ($T = \lfloor (1-\alpha_r)m/r \rfloor$) and blue to rule out $\mathcal{B}_n$ ($k = \lceil (1-\alpha_b)n/d \rceil$) for $m \ge n$ gives $N/r \sim \text{const}\cdot n / (\ln n \ln m)$ (so **$m$ cancels out of `Claim 2`'s exponent** $\ln(N/r) \sim \ln n$!). For every $m \ge n$ in the full superlinear range $m \ll n^2 / ((\ln n)^2 \ln m)$ (strictly beating the trivial $R(\mathcal{B}_m, \mathcal{B}_n) \ge m + n$ whenever $m = n^\theta$ with $1 \le \theta < 2$; e.g. $m = n^{3/2}$ yields exponent $7/4 > 3/2$):
   $$R(\mathcal{B}_m, \mathcal{B}_n) \ge \left(C_{\mathrm{off}}^*(\rho) - o(1)\right) \frac{\sqrt{m}\, n}{\ln n \sqrt{\ln m}}, \qquad \rho := \lim \frac{n\ln m}{m\ln n} \in [0, 1].$$
   In the strictly off-diagonal limit $\rho = 0$ ($m/n \to \infty$), $\alpha_r \to 0^+$ and the optimal constant attains the exact closed form
   $$C_{\mathrm{off}}^*(0) = \frac{\sqrt{2}}{e} \in (0.52026,\; 0.52027),$$
   while uniformly for all $m \ge n$, $C_{\mathrm{off}}^*(\rho) \ge C^* > 0.47528$ (and $> 9/20$ with pure-rational parameters).

3. **Exact Log-Exponent & Constant Optimality Barrier of the `(p1)–(p3)` Framework:**
   Combining the two elementary barriers $c_p e^{-c_p} \le 1/e$ (`Claim 1`), $\frac{(\ln u)^2}{u} \le \frac{4}{e^2}$ (`Claim 2`, equality at $u = e^2$), and $4\alpha_b(1-\alpha_b) \le 1$ proves that **no** parameter tuning $(W, T, r, p, d, \gamma, \alpha_r, \alpha_b)$ inside the `(p1)–(p3)` Poisson-transversal framework can improve the $(\ln n)^{-3/2}$ polylogarithmic exponent or exceed $N \le (C^* + o(1))(n/\ln n)^{3/2}$ (nor exceed $\frac{\sqrt{2}}{e}(n/\ln n)^{3/2}$ even if `Claim 1`'s $\alpha_r$ penalty is ignored). Breaking $(\ln n)^{-3/2}$ therefore requires replacing the $3^N$ union bound in `(p2)` or the $(T+1)^N$ chain bound in `(p3)`.

---

## Verification Artifacts

- **Exact-$\mathbb{Q}$ zero-float Python verifier:** [`src/verify_boolean_ramsey_sharp.py`](src/verify_boolean_ramsey_sharp.py) — pure stdlib (`AST 0/0/0`, `python -W error`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 formalization:** [`lean/BooleanRamseySharp.lean`](lean/BooleanRamseySharp.lean) — zero external dependencies, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** across all 7 headline theorems.

---

## Scope & Attribution

The superlinear $n^{3/2}$-scale Poisson-transversal coloring, properties `(p1)–(p3)`, and Axenovich–Walzer trace induction are due to Gajdzica–Hodor–Micek (`arXiv:2611.37436`, building on Talagrand's random monotone formula). Our barrier applies specifically to the `(p1)–(p3)` framework with independent Poisson transversal families; determining the true growth exponent $\alpha^* \in [3/2, 2]$ of $R(n)$ remains open.
