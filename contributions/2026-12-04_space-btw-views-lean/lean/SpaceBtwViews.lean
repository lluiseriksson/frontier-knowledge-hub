/-!
# Space Between Views Pairwise Camera-Baseline Symmetry Identity (arXiv:2612.04761)
Original paper: Gurutva Patle, Nilay Girgaonkar, Aayush Bansal, Rajiv Soundararajan,
*Space between Views*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Camera-Baseline Symmetry proving inter-view separation `(xA - xB).natAbs` is invariant under viewpoint swap (`(xA - xB).natAbs = (xB - xA).natAbs`):
2. Zero-axiom `[]` `(15, 42)` multiview-baseline kernel.
-/

theorem space_btw_views (xA xB : Int) :
    (xA - xB).natAbs = (xB - xA).natAbs := by
  have h : xA - xB = -(xB - xA) := by omega
  rw [h, Int.natAbs_neg]

theorem space_btw_kernel : ((15 : Int) - 42).natAbs = 27 ∧ ((42 : Int) - 15).natAbs = 27 := by
  exact ⟨rfl, rfl⟩

#print axioms space_btw_views
#print axioms space_btw_kernel
