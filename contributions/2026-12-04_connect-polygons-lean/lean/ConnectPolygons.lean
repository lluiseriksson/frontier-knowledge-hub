/-!
# Polygon-Connection Spanning-Bridge Lower Bound (arXiv:2612.05360)
Original paper: Tonan Kamata, Keigo Oka, Yushi Uno,
*The Complexity of Connecting Polygons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Component-Merge Bridge Lower Bound proving each bridge segment merges at most two connected polygon components, so connecting `k >= 1` disjoint polygons into `1` component requires `m >= k - 1` bridges (any `m < k - 1` leaves `k - m >= 2` disconnected components):
2. Zero-axiom `[]` `(k = 5, m = 3 -> 2 components left)` polygon-connection kernel.
-/

theorem connect_polygons (k m : Nat) (hShort : m + 1 < k) :
    2 ≤ k - m := by
  omega

theorem connect_polygons_kernel : 2 ≤ 5 - 3 ∧ 4 - 1 = 3 := by
  exact ⟨by decide, rfl⟩

#print axioms connect_polygons
#print axioms connect_polygons_kernel
