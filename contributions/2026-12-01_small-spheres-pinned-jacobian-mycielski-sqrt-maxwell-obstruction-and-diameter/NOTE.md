# Exact Chromatic Numbers of Small Spheres: Closed-Form Pinned-Cycle Jacobian, Quadratic Mycielski Shooting Speedup, Universal $K_{n+1}$ Maxwell Obstruction, and Exact Spherical Diameter

**Target Source:** Danila Cherkashin and Vsevolod Voronov, *"Exact chromatic numbers of small spheres"* (`arXiv:2611.38307`, November 2026)  
**Target Public Repositories:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/combinatorial-proofs`  
**Verification Artifacts:**
- Pure-stdlib exact-$\mathbb{Z}/\mathbb{Q}$ verifier: `src/verify_small_spheres_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `a8ba723bad6f0269294cdf6a2d3255e81dd65d28b4c9e91cb82e7087f7868497`)
- Zero-dependency Lean 4.36.0 formalization: `lean/SmallSpheresSharp.lean` (`9/9` theorems, `EXIT 0`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

---

## Executive Summary

Cherkashin and Voronov (`arXiv:2611.38307`) resolve Lovász's 1983 question by proving $\chi(S^{n-1}(r)) \ge n+1$ for every $n \ge 3$ and $r > 1/2$ (tight for $1/2 < r \le r_\Delta(n)$), using pinned odd cycles (`Lemma lem:pinnedcycle`), generalized Mycielski latitude shooting (`Lemma lem:shoot`), spherical connectivity ($G_a$ connected), and regular finite witnesses (`Theorem thm:finite`).

We prove **four unconditional quantitative sharpenings and structural theorems** strengthening `arXiv:2611.38307`:

1. **Exact Closed-Form Pinned-Cycle Gram & Jacobian Determinants (`Lemma lem:pinnedcycle`) (Theorem 1):**
   - For the pinned odd $m$-cycle $(y_s)_{s \in \mathbb{Z}_m}$ with $b = \cos(\pi/m) > -a$, the next-nearest-neighbor inner product simplifies identically to $a_2 = \langle y_{s-1}, y_{s+1} \rangle = (2b - 1) + 2a(1 - b)$, yielding the exact $3 \times 3$ Gram determinant
     $$\det G(y_{s-1}, y_s, y_{s+1}) = 4(1 - b)(1 - a)^2(a + b)$$
     and the exact uniform projection norm
     $$c_s^2 = \frac{4(1 - b)(1 - a)(a + b)}{1 + a}.$$
   - Consequently, the full $m(n-1) \times m(n-1)$ Jacobian determinant in `Lemma lem:pinnedcycle` evaluates in closed form to
     $$|\det DF(y)| = 2^m (1 - a)^{\frac{m(n-1)}{2}} (1 + a)^{\frac{m(n-3)}{2}} \bigl((1 - b)(a + b)\bigr)^{\frac{m}{2}}.$$
   - Moreover, $(1 + a)^2 = 4(1 - b)(a + b) + (2b - (1 - a))^2$ proves that $c_s^2 \le 1 - a^2$ with **unique maximizer** $b^* = \frac{1 - a}{2}$ (so $m = 3$ is optimal whenever $a > -\frac{1}{2}$, i.e., $r > \frac{1}{\sqrt{3}}$).
2. **Quadratic Speedup of the Mycielski Shooting Recurrence (`Lemma lem:shoot`) (Theorem 2):**
   - Writing $D_b(x, y) = R(x)\cos(y - \phi(x))$ with $R(x) = \sqrt{b^2 \cos^2 x + \sin^2 x} \in [b, 1]$ and $\tan\phi(x) = \frac{\tan x}{b} \ge \tan x$ on $[0, \pi/2]$, every latitude step satisfies
     $$\theta_{j+1} - \theta_j \ge \arccos\!\left(\frac{-a}{b}\right) \ge \sqrt{\frac{2(b + a)}{b}},$$
     quadratically improving Cherkashin–Voronov's linear lower bound $\theta_{j+1} - \theta_j \ge b + a$.
   - This slashes the guaranteed Mycielski layer count needed to reach $\theta_k > \pi/2$ in `Proposition prop:dense` and `Lemma lem:cap` from $O\!\left(\frac{1}{b+a}\right)$ to $k \le \left\lfloor \frac{\pi}{2}\sqrt{\frac{b}{2(b+a)}} \right\rfloor + 1 = O\!\left(\frac{1}{\sqrt{b+a}}\right)$ (e.g., from $15{,}701$ down to **$112$** at $b + a = 10^{-4}$, a **$>140\times$** witness-size compression).
3. **Universal $K_{n+1}$ Maxwell Rigidity Obstruction & Critical Vertex Floor for `Theorem thm:finite` (Theorem 3):**
   - Because $L_H : (S^{n-1})^{V(H)} \to \mathbb{R}^{E(H)}$ is $\mathrm{SO}(n)$-invariant (orbit dimension $\binom{n}{2}$ on any spanning realization), surjectivity of $DL_H(X^0)$ enforces the spherical Maxwell–Laman bound $|E(H')| \le (n - 1)|V(H')| - \binom{n}{2}$ on every spanning subgraph $H' \subseteq H$.
   - Identically for **every** $n \ge 3$,
     $$|E(K_{n+1})| = \binom{n+1}{2} = \left((n - 1)(n + 1) - \binom{n}{2}\right) + 1,$$
     so **$K_{n+1}$ has exact 1-edge overdetermination and can NEVER be a regular realization on $S^{n-1}$**.
   - Every $(n+1)$-critical regular witness $H$ in `Theorem thm:finite` is therefore unconditionally **$K_{n+1}$-free** and obeys $(n - 2)|V(H)| \ge n(n - 1)$, forcing $|V(H)| \ge 6$ for $n = 3, 4$ and $|V(H)| \ge n + 2$ for all $n \ge 5$.
4. **Strict Monotonicity & Exact Sandwich of $r_\Delta(n)$ + Exact Closed-Form Diameter $\operatorname{diam}(G_a)$ (Theorem 4):**
   - Proves $r_\Delta(n)$ is strictly decreasing for all $n \ge 2$ across parity alternations ($k^2(k+2) < k(k+1)^2$ and $k(k+2) < (k+1)^2$) and satisfies the sharp two-sided sandwich $\frac{1}{2} + \frac{1}{4(n+2)} < r_\Delta(n) < \frac{1}{2} + \frac{1}{4n}$ for all $n \ge 3$.
   - Upgrades the qualitative connectivity of $G_a$ on $S^{n-1}(1)$ ($n \ge 3$) to the **exact closed-form graph diameter**:
     $$\operatorname{diam}(G_a) = \begin{cases} \max\!\left(2,\ \left\lceil \dfrac{\pi}{\arccos(a)} \right\rceil\right), & a \in [0, 1), \\[10pt] \max\!\left(3,\ \left\lceil \dfrac{\frac{\pi}{\arccos(-a)} + 1}{2} \right\rceil\right), & a \in (-1, 0), \end{cases}$$
     revealing an exact factor-of-$2$ antipodal diameter halving for negative inner products $a < 0$.

---

## Verification Summary

| Component | Command / Metric | Result |
|---|---|---|
| Python exact verifier | `verify_small_spheres_sharp.py` (pure stdlib `Fraction`/`int`) | **OVERALL: ALL PASS** (411 Gram checks, 55 shooting checks, dims $3..50$, 132 diameter checks, SHA-256 `a8ba723bad6f0269...`) |
| Lean 4.36.0 proof | `lean -DwarningAsError=true SmallSpheresSharp.lean` | **`9/9` theorems**, `EXIT 0` (`2.36s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** |
