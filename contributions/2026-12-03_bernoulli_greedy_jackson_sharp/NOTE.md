# Log-Free $O(n^{3/4})$ Jackson-Kernel Bound, $4\times$–$5.86\times$ Lower-Bound Sharpening, and Exact Rational Greedy $B_2$ Dynamics (`arXiv:2612.03754`)

- **Target paper:** Köksal Berkay Denktaş, *"Logarithmic growth of Bernoulli energy for greedy sequences on the circle"*, `arXiv:2612.03754` (`math.NT`).
- **Verifier:** [`verify_bernoulli_greedy_jackson_sharp.py`](src/verify_bernoulli_greedy_jackson_sharp.py) (`python -W error`, pure Python stdlib, **0 floats**, `OVERALL: ALL PASS`, `3,764 ms`, SHA-256 `baa3d15d9c4a4e38795fc70d244d5a7cc144fd900d3a49d50fdd28b940ec019d`).
- **Lean 4.36.0 formalization:** [`BernoulliGreedyJacksonSharp.lean`](lean/BernoulliGreedyJacksonSharp.lean) (**20/20 theorems**, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — strictly cleaner axiomatically than the paper's Mathlib formalization which uses `Classical.choice`).

---

## Summary of Original Results

Denktaş answered Brown and Steinerberger's two open problems for the second Bernoulli kernel $B_2$, extended the logarithmic energy bound to uniformly convex and smoothly perturbed convex kernels, established a non-convex two-sided bound $E_n(f) = O(n^{3/4} \ln n)$ via the Fejér kernel (Proposition 6.1), and proved a polynomial lower bound $E_n(f_s) \ge 2^{-s-1} n^{2-s}$ for $1 < s < 2$ (Proposition 1.6).

We prove **three sharp improvements** and deliver a 100% exact zero-float rational audit:

### 1. Log-Free $O(n^{3/4})$ Improvement of Proposition 6.1 via the Jackson Kernel (Removes $\ln n$ & Sharpens Constant!)
**Theorem A.** *Let $f(t) = \sum_{k \ge 1} 2 c_k \cos(2\pi k t)$ satisfy $a/k^2 \le c_k \le b/k^2$ ($a, b > 0$), with no convexity assumption. Replace the Fejér kernel in Denktaş's Proposition 6.1 by the nonnegative **Jackson kernel** of degree $L = 2M - 2$ ($M \ge 2$):*
$$K_M(t) = \frac{1}{A_M}\left(\frac{\sin(\pi M t)}{\sin(\pi t)}\right)^4 \ge 0, \qquad A_M = \frac{M(2M^2 + 1)}{3}, \qquad v_k = \widehat{K_M}(k) \ge 0.$$
*Then $K_M$ satisfies the three exact closed-form identities:*
1. **Exact First-Mode Deficit & Quadratic Control:**
   $$1 - v_1 = \frac{M}{A_M} = \frac{3}{2M^2 + 1}, \qquad 1 - v_k = 2\int_0^1 \sin^2(\pi k t) K_M(t)\,dt \le k^2(1 - v_1) = \frac{3 k^2}{2M^2 + 1} \quad (\forall k \ge 1).$$
2. **Exact Second Moment (Low-Frequency Energy Sum):**
   $$\sum_{k=1}^{2M-2} v_k k^2 = \frac{M^3(M^2 - 1)}{2(2M^2 + 1)} < \frac{M^3}{4}.$$
   Combined with the exact shallow-minimum bound $e_k = 2 c_k |S_n(k)|^2 \le \frac{f(0)^2}{2 c_k} \le \frac{f(0)^2}{2a} k^2$ (also restoring the factor $\frac{1}{2}$ dropped in Denktaş's line 998), every growing step satisfies
   $$\sum_{k=1}^{2M-2} v_k e_k \le \frac{f(0)^2}{2a} \cdot \frac{M^3(M^2 - 1)}{2(2M^2 + 1)} < \frac{f(0)^2}{8 a} M^3.$$
3. **Log-Free High-Frequency Drift:** Because $c_k \le b/k^2$ cancels $k^2$ in $1 - v_k \le \frac{3k^2}{2M^2+1}$:
   $$r_M = \sum_{k \ge 1} 2 c_k (1 - v_k) \le 2b\left(\frac{3(2M-2)}{2M^2+1} + \sum_{k \ge 2M-1} \frac{1}{k(k-1)}\right) = b\left(\frac{12(M-1)}{2M^2+1} + \frac{1}{M-1}\right) < \frac{7b}{M} \quad (\forall M \ge 2).$$
   (Indeed $7(M-1)(2M^2+1) - M(12(M-1)^2 + 2M^2 + 1) = 10M^2 - 6M - 7 > 0$ for all $M \ge 2$!)
4. **Log-Free Energy & Potential Bounds:** Choosing $M = \lfloor n^{1/4} \rfloor + 1 \ge 2$ (and noting $W_m \le E_m(f) \le m^2 f(0)$, sharpening Denktaş's $2m^2 f(0)$) gives for all $n \ge 1$:
   $$E_n(f) \le m^2 f(0) + f(0) + 7b\,n^{3/4} + \frac{f(0)^2}{8a}\bigl(n^{1/4} + 1\bigr)^3 = O_{a,b,m}\bigl(n^{3/4}\bigr), \qquad \|P_n^f\|_\infty \le \sqrt{f(0) E_n(f)} = O_{a,b,m}\bigl(n^{3/8}\bigr),$$
   **completely eliminating the $\ln n$ factor** from Denktaş's Proposition 6.1 ($O(n^{3/4}\ln n)$)! (Optimizing $M \asymp c n^{1/4}$ gives leading constant $\frac{4}{3^{3/4}}(7b/2)^{3/4}(f(0)^2/a)^{1/4}$.)

### 2. $4\times$–$5.86\times$ Sharpening of Proposition 1.6 (Lower Fourier Bound Alone)
**Theorem B.** *For $f_s(t) = \sum_{k \ge 1} k^{-s} \cos(2\pi k t)$ ($1 < s < 2$) and every list of $n \ge 1$ points on $\mathbb{T}$, retaining the exact weight factor $(1 - k/L)$ inside the Fejér-kernel comparison via weighted AM–GM $x^s(1 - x) \le \frac{s^s}{(s+1)^{s+1}}$ ($x \in (0, 1)$) gives:*
- At Denktaş's own integer choice $L = 2n$:
  $$E_n(f_s) \ge \frac{(s+1)^{s+1}}{s^s} \cdot 2^{-s-1} n^{2-s} > 4 \cdot 2^{-s-1} n^{2-s} \qquad (\text{strictly } > 4\times \text{ tighter for EVERY } s \in (1, 2)\text{!}).$$
- Optimizing $L \approx \frac{s}{s-1} n$ yields the sharp asymptotic constant $\frac{(s+1)^{s+1}(s-1)^{s-1}}{2 s^{2s}}$: at $s = \frac{3}{2}$, $\frac{25\sqrt{5}}{54} \approx 1.035$ vs Denktaş's $2^{-5/2} \approx 0.1768$ (**$5.86\times$ tighter**, exact squared ratio $\frac{25000}{729} > 34.29$!).
- At $s = \frac{3}{2}$, we give a **100% elementary polynomial factorization proof** (zero calculus):
  $$108 - 3125 x^3 (1 - x)^2 = (5x - 3)^2\bigl(12 + 40x + 100x^2 - 125x^3\bigr) \ge 0 \qquad \forall x \in [0, 1].$$

### 3. Exact Zero-Float Rational Greedy $B_2$ Dynamics & Corollary 1.5 Audit
Using exact piecewise-quadratic stationary points $t_j^* = \overline{y} + \frac{2(j+1) - n}{2n}$ and the exact 1-step identity $E_{n+1} - E_n = \frac{1}{6} + 2\min P_n$:
- Verified $E_{2^k} = \frac{1}{6}$ exactly for $k = 0, \dots, 6$ on $m = 1$ ($\{0\}$, van der Corput) and exact Chaix–Faure peak energies $E_1 = \frac{1}{6}$, $E_3 = \frac{1}{4}$, $E_5 = \frac{7}{24}$, $E_{11} = \frac{17}{48}$, $E_{21} = \frac{13}{32}$, $E_{43} = \frac{89}{192}$;
- Verified Denktaş's Figure 1 example ($\{1/3, 4/5\}$): exact first greedy point $x_3 = \frac{1}{15}$, exact $E_{32} = \frac{216211}{1060200}$, and $\|P_n\|_\infty \le 1 + m/2$ at every step across $m = 1, 2, 3$ starts;
- Verified Corollary 1.5's exact chordal Fourier bounds $\frac{1}{k^2} \le \frac{4}{4k^2 - 1} \le \frac{4}{3k^2}$ and exact telescoping sum $\sum_{k=1}^N \frac{4}{4k^2 - 1} = 2 - \frac{2}{2N+1}$.
