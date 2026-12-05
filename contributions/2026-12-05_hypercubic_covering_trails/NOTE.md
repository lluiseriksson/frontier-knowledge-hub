# arXiv:2611.28108 — Covering hypercubic grids by polygonal trails: capacity bounds and the optimum for $P(4,3)$

- **Authors:** Aldo Roberto Pessolano, Marco Ripà
- **arXiv:** `2611.28108` (`math.CO`, 11 Nov 2026)
- **Role in Hub:** Exact geometric capacity bounds for minimum-link covering trails on $P(n,k) = \{0,\dots,n-1\}^k$, exact resolution $h(4,3) = 23$ (including an explicit $23$-segment covering trail inside $[0,4]^3$ and maximal $22$-segment $63$-point trail), ternary exhaustive determinant classification ($80$ cases in $6$ orbits), $h(5,3) \ge 32$, and an explicit $n=2000$ large-grid counterexample refuting prior general formulas.

## Exact Verified Highlights
1. **Unrestricted & Box-Constrained $P(4,3)$ Optimum ($h(4,3)=23$):**
   - Exact rational line-segment checks verify that the $22$-segment trail in Figure 1 has pairwise distinct supporting lines (zero retracing) and covers exactly **63 / 64** grid points, omitting solely `(3, 0, 1)`; appending `(3, 0, 1)` yields a $23$-segment cover of **64 / 64**.
   - Figure 2's $24$-vertex trail stays entirely inside $[0,4]^3$, uses $23$ nondegenerate segments on pairwise distinct supporting lines, and covers all **64 / 64** points of $P(4,3)$.
2. **Capacity Bounds & Nonadjacent Turn Invariant:**
   - Verified Table 1 formulas $h(2,k) = 3 \cdot 2^{k-2}$, $h(3,k) = (3^k - 1)/2$, and higher-dimensional intervals `[85,95]`, `[341,383]`, `[156,184]`, `[781,924]`.
   - Checked Remark's $P(4,2)$ chain `(3,0) -> (-1,0) -> (3,4) -> (3,0)`: segment counts `4, 3, 4`, adjacent intersections empty, segments $1$ and $3$ sharing `(3,0)`, covering `10 = 1 + 3*(4-1)` distinct points.
3. **Exhaustive Ternary $F_3$ Determinant Pairs (`Appendix A`):**
   - Scanned all $5^4 = 625$ integer tuples in $\{-2,-1,0,1,2\}^4$: confirmed **80** nonzero multiples of $3$ (`24` each for $D = \pm 3$, `16` each for $D = \pm 6$), partitioned into 6 disjoint orbits of sizes `[16, 16, 8, 16, 16, 8]`, plus constructive Nat proof that $\lambda = a + 2\mu, \mu = b + 2\lambda \implies \lambda=\mu=a=b=0$.
4. **Large-Grid Refutation at $n = 2000$ (`Appendix B`):**
   - Verified $N_{\mathrm{diag}} = 998244$, $N_{\mathrm{bdry}} = 313600$, numerator `31922438120`, denominator `7960`, and $\lceil 31922438120 / 7960 \rceil = 4010357 > 4005995 = 2000^2 + 3 \cdot 2000 - 5$ (gap `4362`).

## Artifacts
- `verify_hypercubic_covering_trails.py` — Pure-stdlib zero-float rational/integer verifier (`OVERALL: ALL PASS`, `CERT_SHA256=89d6274211012571abbb0dd8dab293cc438f3f7cd42c11a6f7c4528ee8373ae8`).
- `HypercubicCoveringTrails.lean` — 20 constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`).
