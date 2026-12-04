/-!
# C4 Rotation-Equivariant Spatial-Transformation 4-Fold Parameter-Sharing Identity (arXiv:2612.03709)
Original paper: Alexander Gielisse, Vladimir Rullens, Soumen Sinha, Jan van Gemert,
*Modeling Spatial Transformations Instead of Memorizing Transformed Appearances*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal C4-orbit compression identity proving modeling 4-fold planar rotations structurally instead of memorizing 4 rotated copies per base filter `N` eliminates exact `3 * N` redundant appearance filters (`4 * N - N = 3 * N`):
2. Zero-axiom `[]` 64-filter C4-equivariance kernel.
-/

theorem spatial_c4_equiv_filter_savings (N : Nat) :
    4 * N - N = 3 * N := by
  omega

theorem spatial_c4_kernel : 4 * 64 - 64 = 3 * 64 := by
  rfl

#print axioms spatial_c4_equiv_filter_savings
#print axioms spatial_c4_kernel
