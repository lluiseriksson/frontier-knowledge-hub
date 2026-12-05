# Cycle #476 — arXiv:2506.09334 (`High moments of zeta sums`)

**Authors:** Zikang Dong (Soochow), Weijia Wang (Shandong), Hao Zhang (Hunan)
**Source:** [arXiv:2506.09334](https://arxiv.org/abs/2506.09334) (`main.tex`)

## Key Findings & Independent Verification

1. **Hölder Exponent Conservation, Multiscale Geometric Series & Frequency Separation (`sec:lower`, `eq:613-693`):**
   - Verified in exact algebraic arithmetic (`Fraction`, zero floats) that applying Hölder's inequality with dual exponents $(k, k/(k-1))$ to the numerator bound $x(\log y)^{k^2-1}$ and denominator bound $(\log y)^{k^2+1}$ leaves exact exponent $k(k^2-1) - (k-1)(k^2+1) = (k-1)^2$, yielding $x^k(\log(2L))^{(k-1)^2}$.
   - Verified exact multiscale cutoff weight sum $\sum_{h=0}^{\infty} \frac{J_M + h}{20^h} = \frac{20}{19} J_M + \frac{20}{361}$ against truncated sums and confirmed Lemma `lem:rational-frequency`: any two distinct reduced rationals $a/b \ne c/d$ ($a,c \le A$, $b,d \le B$) satisfy $|ad-bc|\ge 1$ and algebraic log-gap $|\log(a/b)-\log(c/d)| \ge \frac{1}{\max(ad,bc)} \ge \frac{1}{AB}$.
2. **Birkhoff Polytope $\mathcal{B}_2$, Exact Euler Local Polynomials & Steinhaus Diagonal $D_k(x)$ (`sec:integer-moments`, `eq:2389-2420`):**
   - Computed exact divisor-product multiplicities $r_{k,x}(n)$ and Steinhaus diagonal sums $D_k(x) = \sum_{n \le x^k} r_{k,x}(n)^2$ directly by combinatorial enumeration over $(k, x) \in \{(2, 12), (2, 16), (3, 6), (4, 4)\}$ and checked exact total-sum conservation $\sum r_{k,x}(n) = x^k$ and positivity $D_k(x) > x^k$.
   - Verified the Birkhoff $\mathcal{B}_2$ segment length $\sqrt{1^2+1^2+1^2+1^2} = 2$ yielding $\binom{2}{1}\frac{\operatorname{vol}(\mathcal{B}_2)}{2^1} = 2$, and evaluated exact local generating polynomials $(1-u)^{2k-1} \sum_{j=0}^{\infty} \binom{j+k-1}{k-1}^2 u^j$: recovers $1$ ($k=1$), exact palindromic $1+u$ ($k=2$, so multiplying by $(1-u)^{4-3} = 1-u$ gives $1-u^2 \implies C_2 = 2/\zeta(2) = 12/\pi^2$), $1+4u+u^2$ ($k=3$), and $1+9u+9u^2+u^3$ ($k=4$).
3. **Dual Transition Regimes & Approximate Functional Equation Scaling (`thm:integer`, `eq:upper-flip`):**
   - Verified the dual cutoff crossing at $L = \min(x, T/x) = \sqrt{T}$, the geometric dyadic sum exponent $\sqrt{T} \cdot (T/x)^{-1/2} = \sqrt{x}$, and the dual-range exponent condition of Theorem `thm:integer`: $x \le T^{1/m}$ guarantees $x^m/T \le 1$, while $x \ge T^{1-1/m+\varepsilon}$ ensures dual length $T/x \le T^{1/m-\varepsilon}$, keeping off-diagonal transfer error $o(1)$ unconditionally.
