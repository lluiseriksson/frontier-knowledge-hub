# Exact Littlestone Dimensions of Intervals & Unions of Intervals (`arXiv:2611.28727`)

- **Paper:** Miit Daga and Swarna Priya Ramu (VIT Vellore), *How many mistakes does it take to learn an interval? Exact Littlestone dimensions of intervals and their unions* (`arXiv:2611.28727`).
- **Source inspected:** `main.tex` (`1-200`)
- **Core Exact Formulas & Combinatorial Results:**
  1. **Universal Three-Regime Switch-Budget Law (`Q_k(d)`, `thm:general`):**
     For switch budget $k \ge 1$ and $d_k = \lceil 3k/2 \rceil$:
     $$Q_k(d) = \begin{cases} d + 1, & 0 \le d \le k,\\ 2d - k + 1, & k \le d \le d_k + k - 1,\\ 2\,Q_k(d - k), & d \ge d_k + k, \end{cases}$$
     with inverse $\nu_k(x) = \max\{d \ge 0 : Q_k(d) \le x\}$ giving the exact Littlestone dimension of the cycle switch family $R_k(x)$ (even $k = 2j$, isomorphic to $U_j(m)$ at $x = m+1$) and the gap family $G_k(x)$ (odd $k$).
  2. **Closed Form for Intervals (`P(d) = Q_2(d)`, `thm:main`, `cor:asym`):**
     - $P(0)=1, P(1)=2, P(2)=3$, $P(2t+1) = 5 \cdot 2^{t-1}$ ($d \ge 3$), $P(2t) = 7 \cdot 2^{t-2}$ ($d \ge 4$), yielding thresholds $1,2,3,5,7,10,14,20,28,40,\dots$.
     - For $m \ge 3$, $\mathrm{Ldim}(\mathrm{Int}_m) = \max\bigl(2\lfloor \lg\frac{4(m+1)}{7}\rfloor,\ 2\lfloor \lg\frac{2(m+1)}{5}\rfloor + 1\bigr) \in (2\lg(m+1) - (2\lg 5 - 2),\ 2\lg(m+1) - (2\lg 7 - 4)]$.
     - Suboptimality of wait-then-binary-search: suffers one extra mistake on $50{,}847 / 10^5$ domains ($m = 7 \implies \mathrm{Ldim}=4$ vs $5$ natural mistakes).
  3. **Even-Budget Union Closed Form & Reduction (`thm:switch`):**
     $\mathrm{Ldim}(C_{n,2j}) = 1 + \mathrm{Ldim}(U_j(n-1))$ and $Q_{2j}(3j + 2jt + i) = (4j + 2i + 1)\,2^t$ for $0 \le i < 2j$, $t \ge 0$.
- **Artifacts:**
  - Exact integer game-tree & regime verifier: `verify_exact_littlestone_intervals.py`
  - Zero-axiom Lean 4 formalization: `ExactLittlestoneIntervals.lean`
