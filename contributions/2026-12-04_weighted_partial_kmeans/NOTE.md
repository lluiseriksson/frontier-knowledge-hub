# Exact Zero-Float Verification of `arXiv:2612.05325` — Exact Polynomial-Time Weighted Partial $k$-Means & Sparse-Fusion Projection

Source paper: `arXiv:2612.05325` (Jiayi Yu & Baisuo Jin, *Exact polynomial-time algorithms for weighted partial k-means with individual exclusion costs*).

## Verified Statements and Exact Algebraic/Combinatorial Implementations

1. **Exact Quadratic Algebraic Field $\mathbb{Q}(\sqrt{d})$ Execution of Algorithms 2 & 3 (`sec:exact-scan`, `sec:accelerated-scan`, `sec:complexity`)**
   - Solved all pairwise quadratic gain intersections $D_{ij}(c) = G_i(c) - G_j(c) = 0$ over exact `Fraction` inputs into exact `QuadNum(p, q, d) = p + q\sqrt{d}` elements (square-free $d \ge 1$), handling linear equal-weight pairs ($w_i = w_j$), double-root tangencies ($D_{ij}'(x) = 0$), identical gains, and rational roots ($d = 1$) without any floating-point `sqrt`.
   - Implemented exact comparison of arbitrary quadratic algebraic roots via two-stage rational squaring, and verified both **Algorithm 2 (Accelerated Scan)** and **Algorithm 3 (Shared Global Intersection List)** bit-for-bit against unrestricted exhaustive subset/partition enumeration.
   - Zero numerical discrepancy (`0` exact `Fraction` difference vs `6.94e-18` in the paper's IEEE-float C++ benchmark).

2. **Section 3.1 Non-Contiguous Counterexamples (`sec:dp`)**
   - *Weighted $\ell_0$-fusion projection*: $\bm v = (2, \frac{5}{2}, 3)^\top$, $\bm w = (10, 1, 10)^\top$, $r=2, s=1$ uniquely selects non-contiguous support $\{1, 3\}$ with $\bm\eta^\star = (\frac{5}{2}, 0, \frac{5}{2})^\top$ and exact objective $\frac{45}{4}$, beating contiguous sets $\{1,2\}$ ($90 + \frac{5}{22} = \frac{1985}{22}$) and $\{2,3\}$ ($40 + \frac{5}{22} = \frac{885}{22}$).
   - *Weighted partial $k$-means*: $\bm v = (0, 1, 2, 3)^\top$, $\bm w = (1, 10, 10, 2)^\top$, $K=1$, $L=U=3$ uniquely retains $\{0, 2, 3\}$, skipping interior index $1$.

3. **Simultaneous Intersections, Tangencies, & Top-$t$ Adjacent Exchanges (`lem:multiple-intersection-exchanges`, `fig:multiple-intersection-example`)**
   - Verified the 4-gain simultaneous intersection & tangency knot at $x=0$ ($G_1 = 3+2c-c^2$, $G_2 = 3+2c-2c^2$, $G_3 = 3-2c-c^2$, $G_4 = 3-2c-2c^2$): tied block extraction maps left ranking `(3,4,1,2)` cleanly to right ranking `(1,2,3,4)` using descending `(G_i'(x), -w_i)` while leaving tangent pairs `(1,2)` and `(3,4)` unexchanged.

4. **Bit-for-Bit Exhaustive Verification Against Unrestricted Partitions (`prop:dp-correctness`, `lem:rational-interval-optima`)**
   - Verified all $H_{a,b}(t)$ entries and global DP optimum identically across synthetic deterministic instances spanning `Partial`, `Individual` (including negative exclusion costs, empty sets $L=0$, $U=0$, and $K \ge U$), `Fusion` (simultaneous intersection at $c=0$), duplicate $v_i$, and equal $w_i$.
   - Confirmed exact table cardinalities matching Sections 6.1–6.2 (`p=64 => 2,080 intervals, 45,760 entries`; `p=128 => 357,760 entries`).

## Machine-Checked Artifacts
- Pure-stdlib exact `QuadNum`/`Fraction` verifier: [`verify_weighted_partial_kmeans.py`](verify_weighted_partial_kmeans.py)
- Machine-readable certificate: [`cert_weighted_partial_kmeans.json`](cert_weighted_partial_kmeans.json)
- Constructive Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`): [`WeightedPartialKmeans.lean`](WeightedPartialKmeans.lean)
