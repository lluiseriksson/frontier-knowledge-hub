# Radar Sweep #114 — `arXiv:2611.38382` (Karpenkov, Pratoussevitch, & Sheppard, On Sums of Angles in Integer Geometry)

- **Date:** `2026-12-01`
- **Source:** Oleg Karpenkov, Anna Pratoussevitch, & Rebecca Sheppard, *"On sums of angles in integer geometry"* (`arXiv:2611.38382`, `math.NT` / `math.MG`)
- **Contribution:** **Contribution #127** — [`contributions/2026-12-01_integer-geometry-angle-sums-gl2z-unification-and-telescoping-duality/NOTE.md`](../contributions/2026-12-01_integer-geometry-angle-sums-gl2z-unification-and-telescoping-duality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-01-136`
- **Status:** `completed_verified` (`OVERALL: ALL PASS` exact-$\mathbb{Z}/\mathbb{Q}$ SHA-256 `8d0ebdb9d0526056` + Lean 4.36.0 `14/14` theorems, `2/14` `[propext]`-only, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

## Key Sharpenings & Verified Results

1. **Universal 1-Line $\operatorname{GL}_2(\mathbb{Z})$ Angle-Sum Formula:** Collapses all 14 piecewise cases of `Theorem 3.2`, `Example 3.2`, `Proposition 3.3`, and `Theorem 3.5` into $(y, x)^T = M(A) E(c) M(B) e_1$, verified with 0 mismatches across `1,800` `Theorem 3.2` triples and `127` `Theorem 3.5` ($c = -1$) pairs.
2. **Exact Arbitrary-Length Telescoping Duality Collapse & Unrestricted `Proposition 3.3`:** Proves $M(\beta) E(-1) M(\pi/2 - \beta) = \begin{pmatrix} 1 & 1 - \lceil \beta \rceil \\ 0 & -1 \end{pmatrix}$ inductively over arbitrary LLS-sequences (`1,092` sequences checked), yielding $E(p) M(\beta) E(-1) M(\pi/2 - \beta) E(q) = E(p - 1) E(1) E(q - \lceil \beta \rceil)$ for **all** $p, q \in \mathbb{Z}$ (lifting the $p, q \ge 0$ restriction of `Proposition 3.3`).
3. **Exact Matrix Proofs of Zero-Concatenation Rules & `Theorem 3.2` $c = -2$ Lower-Shear Cancellation:** Proves all three zero-concatenation rules as exact 2×2 matrix identities and proves $E(1) E(-1) E(u) E(v) = \begin{pmatrix} 1 & 0 \\ -u & 1 \end{pmatrix} E(1) E(v - 1)$, explaining why $\hat b_{2\hat m}$ drops out identically in `Theorem 3.2` line 499.
4. **Exact Adjacency-Dual Matrix Laws:** Proves $M(A^t) = M(A)^T$ and certifies across `1,092` sequences that $y(A^\bot) = y(A)$, $x(A^\bot)\cdot x(A) \equiv -1 \pmod{y(A)}$, $x((A^\bot)^t) + x(A) \equiv 0 \pmod{y(A)}$, $(A^\bot)^\bot = A$, and $(A^t)^\bot = (A^\bot)^t$.
