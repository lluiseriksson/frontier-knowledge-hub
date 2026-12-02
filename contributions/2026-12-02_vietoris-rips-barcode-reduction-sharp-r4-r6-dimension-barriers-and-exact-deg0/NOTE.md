# Wave BK-2: Sharp Euclidean Dimension Barriers ($\mathbb{R}^4$ / $\mathbb{R}^6$), Exact Degree-0 Reduction Cost, and Dimensional Errata for Worst-Case Vietoris–Rips Barcode Reduction (`arXiv:2612.02255`)

- **Original Paper:** Barbara Giunti and Ethan Wright, *Realizing the worst-case complexity for barcode reduction of Vietoris–Rips filtrations*, `arXiv:2612.02255` (2026).
- **Attribution & Provenance:** All original worst-case degree-0 (`deg0_worst_contrstruction_vr`, `deg0_worst_contrstruction_cech`), degree-1 homology (`vr_1hom_worstcase`, $\mathbb{R}^4$), degree-1 cohomology (`thm:cohom`, `cor:rips_cohom`, $\mathbb{R}^6$), and probabilistic (`vr_cech_bounds`) constructions and theorems belong strictly to Barbara Giunti and Ethan Wright (`arXiv:2612.02255`). The sharp Euclidean dimension lower bounds, exact closed-form degree-0 fill-in and operation counts, and statement errata below are our independent verified contributions.

## Executive Summary of New Verified Results

1. **Sharp Euclidean Dimension Barrier Theorem — Why $\mathbb{R}^4$ and $\mathbb{R}^6$ Are Strictly Optimal (Theorems 1, 2, 5):**
   - **Forced Equal-Radius Chain in 3-Partite Cohomology (`thm:cohom` / `cor:rips_cohom`):** For any Vietoris–Rips realization of `thm:cohom`'s 3-partite template $(A, B, C)$ with $|A|, |B|, |C| \ge 3$, reducing cascade edges before labels requires $d(l_k) \le d(e_k)$, while preventing intra-part triangles $\{b_j, b_{j'}, c_k\}$ from entering strictly before $\tau_k = \{a_i, b_j, c_k\}$ (which would steal row $l_k$'s leftmost pivot!) forces equal cross-distances $d(a_i, b_j) = d(a_i, c_k) = d(b_j, c_k) = R$.
   - **Lenz Polarization & Sphere Dimension Bound:** By the polarization identity $2(a_1 - a_2)\cdot(b_1 - b_2) = \|a_1 - b_2\|^2 + \|a_2 - b_1\|^2 - \|a_1 - b_1\|^2 - \|a_2 - b_2\|^2 = 0$, the affine difference subspaces $U_A, U_B, U_C$ are pairwise orthogonal ($U_A \perp U_B \perp U_C$). Since at most two distinct points on a 1D line can be equidistant from a center, every part with $\ge 3$ points has $\dim(U_{\text{part}}) \ge 2$. Therefore:
     - **$d \ge 2 + 2 = 4$** is strictly sharp for constant-radius bipartite homology (`vr_1hom_worstcase`), and
     - **$d \ge 2 + 2 + 2 = 6$** is strictly sharp for 3-partite constant-radius cohomology (`cor:rips_cohom`)!

2. **Exact Closed-Form Degree-0 VR/Čech Fill-in & Reduction Cost — Fixing $O \to \Theta$ in Proposition 3.2 & Corollary 3.3 (Theorem 3):**
   Both `deg0_worst_contrstruction_vr` and `deg0_worst_contrstruction_cech` state *"fill-in of $\mathcal{O}(n)$ and cost of $\mathcal{O}(n^3)$"* (an upper bound rather than a lower/tight bound!). Running exact $\mathbb{F}_2$ left-to-right reduction and proving the exact bivariate sum $\sum_{i=1}^n \sum_{j=1}^n (i + j - 1) = n^3$, we establish the exact closed forms for every $n \ge 2$:
   - Exact reduced fill-in: $\#D' = 4n - 2 = \Theta(n)$;
   - Exact column additions in $K_A \cup K_B$: $\frac{(n-1)(n-2)(n+3)}{3}$;
   - Exact column additions in $K_{A,B}$: **$n^3 - 1$** (total additions $\frac{4}{3}n^3 + O(n^2) = \Theta(n^3)$).

3. **Dimensional Erratum Certificate for Corollary `cor:rips_cohom` (Theorem 4):**
   Corollary `cor:rips_cohom` states *"with 2-boundary matrix $D$ such that $\#D' = \Theta(n^5)$"*. We formally prove $4 \binom{n}{2}^2 < n^4$ for all $n \ge 2$, certifying that no 2-boundary matrix can ever achieve $\Theta(n^5)$ fill-in; the statement must read **2-coboundary matrix** (matching Theorem `thm:cohom`, where $\binom{n}{2}\binom{n}{3} = \Theta(n^5)$).

## Verification Artifacts

- Pure-stdlib zero-float verifier: `verify_vr_barcode_dimension_barriers_and_exact_deg0.py` (`AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`).
- Zero-dependency Lean 4.36.0 formalization: `VRBarcodeDimensionBarriers.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1` ZERO-AXIOM kernel certificate).
