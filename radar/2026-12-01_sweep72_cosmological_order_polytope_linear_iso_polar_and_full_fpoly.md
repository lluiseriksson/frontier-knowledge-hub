# Radar Sweep — Cosmological & Order Polytope Duality (`arXiv:2611.41570v1`)

- **Date:** 2026-12-01
- **Target:** S. Forcey & R. Glew, *Cosmological polytopes are dual to order polytopes*, [`arXiv:2611.41570v1`](https://arxiv.org/abs/2611.41570) (`math.CO`).
- **Action:** Exact linear/affine strengthening + constructive resolution of Section 5.1's open question & Footnote 1 + full-$\mathcal{C}_G$ $f$-polynomial master theorem + Lean 4.36.0 (`0 Classical.choice`) formalization.
- **Contribution:** `contributions/2026-12-01_cosmological-order-polytope-linear-iso-polar-and-full-fpoly/NOTE.md`.

## Key Findings

1. **Exact Linear Isomorphism $T_G(\mathcal{C}_G^{\mathrm{AB}}) = \mathcal{C}_G^{\mathrm{root}}$ & Unconditional Footnote-1 Proof:**
   - Block-triangular matrix $T_G = \begin{pmatrix}-\frac{1}{2}I_V & -\frac{1}{2}B_G \\ 0 & I_E\end{pmatrix}$ ($\det = (-1/2)^{|V|}$) maps all Arkani-Hamed–Benincasa–Postnikov vertices (ordinary edges AND loops) point-for-point onto Forcey–Glew's root-polytope vertices, upgrading combinatorial equivalence to exact linear isomorphism and settling Footnote 1 unconditionally via explicit strict separating functionals.
2. **Affirmative Constructive Resolution of Section 5.1's Open Question (line 461) & Universal 0/1 Facet Normals:**
   - Both Galashin's $\mathcal{O}_{\mathrm{Gal}}(P'(G))$ and `mppfull` Sec. 8.2's $\mathcal{O}_2(P'(G))$ contain the canonical rank-linear interior point $x^{(0)}$ ($\Delta = 1/M$, uniform edge coordinates $1/M$ satisfying all cycle equations because $P'(G)$ is graded), and polar-dualizing around $x^{(0)}$ in the $x_\star=0$ gauge literally recovers $M\cdot\mathcal{C}_G^{\mathrm{root}}$.
   - Every facet $F_H$ of $\mathcal{C}_G^{\mathrm{root}}$ has exact 0/1 normal $\mathbf{1}_H$ with $\langle \mathbf{1}_H, \mathbf{y}\rangle \in \{0,-1\}$ (universal lattice width 1).
3. **Full Cosmological Polytope $\mathcal{C}_G$ Hypergraphic $f$-Polynomial Master Theorem:**
   - Extends Corollary 4 (`effy`) from the scattering facet $F_G$ to the entire cosmological polytope $\mathcal{C}_G$ for every isolated-vertex-free pseudo-hypergraph $G$:
     $\hat{f}_{\mathcal{C}_G}(t) = t^{|V|+|E|-1} + \sum_{\emptyset\neq W\subseteq V}\sum_{E_H\subseteq E[W]} t^{|V|-|W|+|E|-|E[W]|+|E_H|-1}(1+t)^{|E[W]|-|E_H|} f_{\Delta_{(W,E_H)}}(t)$ (verified across 7 benchmark pseudo-hypergraphs).
4. **Exact Cross-Section Affine Equivalence & 4-Typo Audit:**
   - Exhibits the exact affine bijection $\Phi(\mathbf{x}) = -|E|\mathbf{x}|_V$ from $F_G \cap \{x_e=1/|E|\}$ onto $\Delta_G$, and logs 4 minor typos in `equivonn.tex` (lines 196, 205, 308, 525).

## Verification
- **Python:** `verify_cosmological_order_duality.py` (`AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 73af8f433cb16481`, `OVERALL: ALL PASS`).
- **Lean 4.36.0:** `CosmologicalOrderDuality.lean` (4/4 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).
