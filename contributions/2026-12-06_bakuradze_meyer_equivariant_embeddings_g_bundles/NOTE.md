# Malkhaz Bakuradze & Ralf Meyer (arXiv:2511.00734) — On Equivariant Embeddings of G-Bundles

- **Source:** [arXiv:2511.00734](https://arxiv.org/abs/2511.00734) (`Embedding_G-bundles.tex`)
- **Authors:** Malkhaz Bakuradze (Tbilisi State University), Ralf Meyer (Universität Göttingen)
- **Domain:** Equivariant K-Theory, Real/Quaternionic Vector Bundles & Topological Phases

## Core Results

1. **Equivariant Embedding & Unstabilisation Criteria via Stabiliser Multiplicities (Abstract & Sections 2–5):**
   For a compact group $G$, Bakuradze and Meyer establish explicit sufficient conditions for embedding one $G$-equivariant vector bundle $V$ into another $E$ over a finite-dimensional $G$-CW complex $X$ and for stable isomorphism to force genuine isomorphism—formulated in terms of multiplicities of irreducible representations of stabiliser subgroups $G_x$.
2. **Unified Treatment of "Real" and "Quaternionic" Bundles via Group Extensions (`pro:C-vector_bundle_rewrite`, Section 2):**
   Complex and $(G, \gamma)$-equivariant vector bundles (including "real" and "quaternionic" bundles arising from time-reversal symmetry $T^2 = \pm 1$) are realized as ordinary equivariant $\mathbb{R}$-vector bundles over semidirect extensions by $\mathbb{Z}/4$, $D_4$, or $Q_8$ (where the central involution acts as $-1$ on fibers). When stabiliser groups admit unique irreducible compatible representations, multiplicity bounds collapse to vector-bundle rank thresholds (recovering classical Husemoller and Bakuradze–Meyer stabilization).
3. **Symmetry-Protected vs Fragile Topological Phases (Section 7):**
   Provides computable band-count bounds under crystallographic point-reflection symmetry (showing stable isomorphism coincides with isomorphism in dimension $\le 4$, while illustrating failure over $S^1$ with $\mathbb{Z}/2$-action).

## Verification Summary

- `verify_bakuradze_meyer_equivariant_embeddings_g_bundles.py`: Exact integer/rational representation checks for the shift-to-$\mathbb{R}$ functor ($\mathbb{Z}/4$ complex matrix $J^2 = -I_2$ and $Q_8$ quaternionic $4 \times 4$ matrices $I^2 = J^2 = K^2 = IJK = -I_4$), character orthogonality and regular-representation multiplicities on $D_4$ and $\mathbb{Z}/4$, and Husemoller / Bakuradze–Meyer $\mathbb{R}/\mathbb{C}/\mathbb{H}$ stable-to-unstable rank cutoffs across $G$-CW dimension $d = 1..10$.
- `BakuradzeMeyerEquivariantEmbeddingsGBundles.lean`: 20 Lean 4.36.0 theorems formalizing real/complex/quaternionic fiber rank doublings (`2*r`, `4*r`), crystallographic dimension $\le 4$ thresholds, $\mathbb{Z}/4$ and $Q_8$ extension orders, and stabiliser representation multiplicity bounds (zero bad axioms, zero `omega`).
