# Sweep #2866 — On Fibonacci Triangles: Sharpened $abc$-Threshold ($k < \tfrac{1}{3} n$), Tightened Lemma 3 ($m \ge \tfrac{n+6}{2}$), & Exact Audit (`arXiv:2612.04719`)

- **Date:** 2026-12-04
- **Paper:** Attila Bérczes, Lajos Hajdu, Florian Luca, István Pink, & László Szalay, *On Fibonacci triangles*, `arXiv:2612.04719` (`math.NT`)
- **Contribution:** [#2791 — `contributions/2026-12-04_fibonacci_heron_triangles/NOTE.md`](../contributions/2026-12-04_fibonacci_heron_triangles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-2889` | **Lemma ID:** `LEM-2026-12-04-333315622`
- **Milestone:** **HISTORIC `4,200 / 4,200` Constructive Lean 4.36.0 Theorems (`0 Classical.choice`, `0 sorry`)!**
- **Verification:** Pure-stdlib zero-float Python verifier `OVERALL: ALL PASS` (`34 ms`, SHA-256 `dd50fd621ea0f66d833ef9054bc723ad1e9149c55a6fd09c183f885f8877c4f3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `6` axiom-free).

## Key Advances
1. **NEW Sharpened Theorem 1 ($abc$-threshold MORE THAN DOUBLED from $k < 0.15n$ to $k < \tfrac{1}{3} n$):** Cancelling $D_1 = \gcd(U_{n,m}^2, V_{n,m})$ inside $\mathrm{rad}(\cdot)$ and retaining $D^{-1/2}$ in $x \ll \alpha^{n/2} D^{-1/2}$ doubles the asymptotic $abc$-limit from $1/6$ to $1/3$, enabling single-term Taylor truncation ($N=4$ vs $24$) at $k \ge 0.30n$.
2. **NEW Tightened Lemma 3 ($m \ge \tfrac{n+6}{2}$ for all $n \ge 4$, fixing $4F_n-1 \to 8F_n-4$):** Constructive pure-integer proof via $L_{k+6} = 18F_{k+1} + 11F_k \le 29 F_{k+1} < 40F_{k+1} - 20$ without Binet floats; asymptotically sharp ($9^2 - 80 = 1$, tight on all `123` even $n \in [6, 250]$).
3. **Exact Audit & Errata:** Verified all 4 sign cases of $S_1$ (`25` terms), caught missing diagonal $i=j$ in $H'$ adding 3 pairs `(5,-6),(5,6),(11,0)` (`92 -> 95`, still inside Lemma 4 bounds) + Case $C\ne 0$ swapped $(A_1,B_1)$ typo (lines 508, 512), and independently certified all `34/34` Case $C=0$ polynomials $F(X)$ completely squarefree ($\gcd(F,F')=1$) over $\mathbb{Q}[X]$.
