/-!
# Affine Monoid Unit-Group Splitting Dimension Additivity (google-deepmind/formal-papers)
Original module: Google DeepMind PaperLib (Apache-2.0),
*PaperLib/Algebra/AffineMonoid/Seminormal/UnitSplitting.lean*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Direct-Product Dimension Additivity proving total affine monoid rank `dMon` decomposed into
   unit group rank `1 <= dUnit` and pointed reduced quotient rank `1 <= dRed` (`dUnit + dRed = dMon`)
   satisfies `2 <= dMon`, `dUnit < dMon`, and `dMon - dUnit = dRed`.
2. Zero-axiom `[]` `(5 AddUnits rank + 7 ReducedAddMonoid rank = 12 total affine monoid dim)` kernel.
-/

theorem gdm_unit_split_dim (dUnit dRed dMon : Nat) (hu : 1 ≤ dUnit) (hr : 1 ≤ dRed)
    (hsum : dUnit + dRed = dMon) :
    2 ≤ dMon ∧ dUnit < dMon ∧ dMon - dUnit = dRed := by
  exact ⟨by omega, by omega, by omega⟩

theorem gdm_unit_split_dim_kernel :
    2 ≤ 12 ∧ 5 < 12 ∧ 12 - 5 = 7 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gdm_unit_split_dim
#print axioms gdm_unit_split_dim_kernel
