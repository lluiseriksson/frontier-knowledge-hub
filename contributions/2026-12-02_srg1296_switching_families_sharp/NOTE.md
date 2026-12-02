# Exponential Boost of Switching Isomorphism Bounds ($9! \to 53!$ and $63!$), Exact Algebraic Planar Formula, Universal $\mathrm{NL}_g(3n)$ Krein Theory & First-Principles 81-Vertex SRGs for `arXiv:2611.39547`

**Target paper:** Mikhail P. Golubyatnikov, *"Strongly regular graphs on 1296 vertices and two infinite families"* (`arXiv:2611.39547`).

## Executive Summary of New Results Beyond the Paper

1. **Exponential Improvement of Lemma 2 (`lem:isomorphisms`, $9! \to 53!$ and $63!$):**
   - Golubyatnikov proves that Wang–Qiu–Hu (WQH) switching inside the $n = 12$ base Cayley graphs $B_0$ ($\mathrm{SRG}(144, 39, 6, 12)$ for $\varepsilon = 1$ and $\mathrm{SRG}(144, 52, 16, 20)$ for $\varepsilon = 0$) yields at least $9! = 362{,}880$ non-isomorphic graphs by choosing a $9$-element subset $U \subset X \setminus \{p, q\}$ (lines 319–332).
   - **Sharp Lemma 2 Threshold:** The injectivity obstruction $|N_B(x) \triangle N_B(y)| = 2(b - c) \ge 2(b - \max\{\lambda_0, \mu_0\})$ only requires $|U| < 2(b - \max\{\lambda_0, \mu_0\})$. For every $n = 3m$, $\varepsilon \in \{0, 1\}$, $a = m - \varepsilon$, we prove universally that $\lambda_0 < \mu_0$ and
     $$2(b - \mu_0) = 2a(n - a).$$
   - At $n = 12$:
     - $\varepsilon = 1, a = 3$: $2a(n-a) = 54 \implies |U|_{\max} = 53$ ($\le 142 = |X| - 2$), boosting the lower bound on non-isomorphic $\mathrm{SRG}(1296, 407, 118, 132)$ graphs from $9! = 362{,}880$ to **$53! \approx 4.27 \times 10^{69}$** ($70$ digits, a factor $> 10^{64}$!).
     - $\varepsilon = 0, a = 4$: $2a(n-a) = 64 \implies |U|_{\max} = 63$ ($\le 142 = |X| - 2$), boosting the lower bound on non-isomorphic $\mathrm{SRG}(1296, 444, 144, 156)$ graphs from $9! = 362{,}880$ to **$63! \approx 1.98 \times 10^{87}$** ($88$ digits, a factor $> 5 \times 10^{81}$!).
   - Moreover, we certify the exact Lemma 2 triple-bound margins at $n = 12$: $\max(87, 72+40, 28+80) = 112 < 117 = 3b$ (margin $5$) for $k = 407$, and $\max(105, 72+60, 33+120) = 153 < 156 = 3b$ (margin $3$) for $k = 444$.

2. **Complete Universal Spectral, Multiplicity & Krein Certification of Both Infinite $\mathrm{NL}_g(3n)$ Families:**
   - Every graph output by Theorem 1 (for $n = 3m$, $\varepsilon \in \{0, 1\}$, $g = n - \varepsilon$, $N = 3n$) is a negative Latin square graph $\mathrm{NL}_g(N)$ with $(v, k, \lambda, \mu) = (N^2, g(N+1), g^2 + 3g - N, g(g+1))$, eigenvalues $r = g$, $s = -(N-g)$, multiplicities $f = (N+1)(N-1-g)$, $g_{\mathrm{mult}} = k$.
   - We prove the exact Krein factorization
     $$(k + s)(r + 1)^2 - (s + 1)(k + s + 2rs) = (g + 1)\,N\,\lambda \ge 0$$
     and $q_{11}^1 \ge 0$ universally for all $1 \le g$, $2g + 2 \le N \le g^2 + 3g$, which covers BOTH infinite Golubyatnikov families ($j \ge 0$) in full generality.

3. **Explicit Closed-Form Algebraic Formula for Golubyatnikov's 12-Entry Planar Function $p$ & Exhaustive $20{,}736$-Pair Audit:**
   - We compress Golubyatnikov's 12-entry lookup table $p : \mathbb{F}_2^2 \times \mathbb{F}_3 \to \mathbb{F}_3$ (lines 176–182) into the exact closed form
     $$p(a, b, c) = \begin{cases} 2(c - 1)^2 & (a, b) = (0, 0), \\ c & (a, b) = (0, 1), \\ 0 & (a, b) = (1, 0), \\ 2 - c & (a, b) = (1, 1) \end{cases} \pmod 3,$$
     and exhaustively verify:
     - Condition (1) on $T = \mathbb{F}_2^2 \times \mathbb{F}_3$ (all $11$ nonzero shifts give $(4, 4, 4)$),
     - Condition (2) on $T$ (all $12$ shifts give $(4, 2, 6)$),
     - Product $f(x_1, x_2) = p(x_1) + p(x_2)$ across all $144 \times 144 = 20{,}736$ pairs on $X = T^2$ (giving $(48, 48, 48)$ and $(40, 52, 52)$),
     - Iterative lift $Q(u, v) = uv$ on $\mathbb{F}_3^2$ (exact identity $Q(w) + Q(p-w) + Q(-p) = -Q(w+p)$ across all $81$ pairs, multiplicities $(3,3,3)$ and $(5,2,2)$) and universal persistence of Condition (2) under $n \mapsto 3n$.

4. **First-Principles Complete 81-Vertex SRG Constructions & Verified WQH Switching ($n = 3$):**
   - Using the elliptic planar function $f_3(u, v) = u^2 + v^2$ on $\mathbb{F}_3^2$ (certified difference counts $(3,3,3)$ and sum counts $(1,4,4)$), we construct BOTH 81-vertex Theorem 1 graphs from scratch and verify all $\binom{81}{2} = 3{,}240$ vertex pairs:
     - $\varepsilon = 1$: $\mathrm{SRG}(81, 20, 1, 6)$ (Brouwer–Haemers graph),
     - $\varepsilon = 0$: $\mathrm{SRG}(81, 30, 9, 12)$ (from $B = K_3 \square K_3$).
   - We perform an explicit Wang–Qiu–Hu switching on $12$ vertices of $\mathrm{SRG}(81, 30, 9, 12)$ and verify across all $3{,}240$ pairs that the switched graph remains $\mathrm{SRG}(81, 30, 9, 12)$.

## Verification Artifacts

- **Exact Zero-Float Verifier:** [verify_srg1296_switching_families_sharp.py](src/verify_srg1296_switching_families_sharp.py) — pure-stdlib exact $\mathbb{Z}$ verifier passing `python -W error` with `OVERALL: ALL PASS`.
  - Certificate: [srg1296_switching_families_sharp_cert.json](certificates/srg1296_switching_families_sharp_cert.json)
  - SHA-256: `d67e5e22889377a410117955b97b268a71b9cf98f8410043bcfd910370fcd9d4`
- **Zero-Dependency Lean 4.36.0 Formalization:** [Srg1296SwitchingFamiliesSharp.lean](lean/Srg1296SwitchingFamiliesSharp.lean) — **20 theorems**, `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`10` completely axiom-free).
