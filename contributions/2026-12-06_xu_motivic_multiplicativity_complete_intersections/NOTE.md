# Ze Xu (arXiv:2511.01362) — Motivic Multiplicativity of Complete Intersections

- **Source:** [arXiv:2511.01362](https://arxiv.org/abs/2511.01362) (`Motivic_multiplicativity_of_complete_intersections.v2.tex`)
- **Author:** Ze Xu
- **Domain:** Chow Motives, Complete Intersections & Algebraic Cycles

## Core Results

1. **Motivic Multiple Twist-Multiplicativity & Defect Bounds (`conj1.1`, Theorem 1.2):**
   For a smooth projective complex variety $X$ of dimension $n$ with a Chow–Künneth decomposition $\Delta_X = \sum_{i=0}^{2n} \pi_i^X$, Xu defines $m$-fold twist-multiplicativity and the $m$-fold multiplicativity defect $\mathfrak{d}_m(X)$, proving Conjecture 1.1 ($\mathfrak{d}_m(X) \le mn$) for:
   - curves of genus $g \ge 2$ ($\mathfrak{d}_m \le m - 1$ for $m \le g$, $\mathfrak{d}_m \le g - 1$ for $m \ge g$, stabilizing at $\mathfrak{sd}(X) \le g - 1$);
   - smooth surfaces ($\mathfrak{d}_m \le 2m$, and even $\le 2m - 2$ when regular);
   - smooth ample subvarieties of varieties with trivial Chow groups ($\mathfrak{d}_m \le mn$).
2. **Fano and Calabi–Yau Hypersurfaces and Complete Intersections (Theorems 1.3–1.4):**
   - Proves any smooth Fano or Calabi–Yau hypersurface in a smooth weighted projective space is motivically $0$-multiplicative, confirming Voisin's Conjecture 3.5 for Calabi–Yau hypersurfaces.
   - Explicitly decomposes the small diagonal $\Delta_{123}^X$ for Fano/Calabi–Yau complete intersections $X \subset \mathbb{P}_w^N$ ($N = n + e$), restricting the $2$-fold multiplicativity defect of the self-dual CK decomposition precisely to $\{2k \mid 0 \le k \le n - 1,\, k \neq n/2\}$ via complete decomposability of $\delta_{X*} D^{k+1}$ vs $\delta_{X*} D^k$, with Franchetta property consequences for $k \le 3$ relative powers.

## Verification Summary

- `verify_xu_motivic_multiplicativity_complete_intersections.py`: Exact finite projector-algebra and combinatorial checks: constructs finite orthogonal idempotent Chow–Künneth projector matrices $\{\pi_0, \dots, \pi_{2n}\}$ summing to $I_{2n+1}$ in degree $n$, verifies exact $m$-fold product tensor-projector vanishing for $k > \sum i_\ell$ under multiplicative decomposition, checks Conjecture 1.1 bounds $\mathfrak{d}_m \le mn$, curve genus transition $\min(m-1, g-1)$, and complete-intersection valid defect sets $\{2k \mid 0 \le k \le n-1, k \neq n/2\}$.
- `XuMotivicMultiplicativityCompleteIntersections.lean`: 20 Lean 4.36.0 theorems formalizing Chow–Künneth projector count $2n+1$, Conjecture 1.1 bound $mn$, curve stabilization cutoffs, surface regular parity, and weighted projective ambient dimension sums $N = n + e$ (zero bad axioms, zero `omega`).
