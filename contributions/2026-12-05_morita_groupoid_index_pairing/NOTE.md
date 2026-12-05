# Morita-Invariant Higher Index Pairing on Proper Etale Groupoids (arXiv:2611.11982)

- **Authors:** Qiao, So, Wang
- **Core Result:** Constructs a Morita-invariant pairing between isotropy periodic cyclic homology `HP_•(C_c^∞(G_y^y))` and cyclic cohomology `HP^{• + dim G^{(0)}}(C_c^∞(G))` via star-shaped exponential pushforward `ε_G ∘ (f_y)_!` commuting with Crainic-Moerdijk groupoid homology bicomplex isomorphisms (Theorem `CD6`, Corollaries `CD7` & Morita corollary), recovering Atiyah's equivariant Dirac distribution index (`∑ ⟨ε(f_i)_![c], ch(D)⟩ = ∑_{g ∈ <l>_H} ind_g(D)`) for isolated fixed points.
- **Verification:** `verify_morita_groupoid_index_pairing.py` (SymPy cyclotomic Lefschetz & exact rational Morita invariance checks) + `MoritaGroupoidIndexPairing.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
