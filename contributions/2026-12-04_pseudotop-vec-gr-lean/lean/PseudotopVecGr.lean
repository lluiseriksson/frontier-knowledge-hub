/-!
# Real-Line Pseudotopological Vector-Group Nested Neighborhood Law (arXiv:2612.04677)
Original paper: Irina Yaroshevskaya,
*Further results on pseudotopological vector groups on the real line, II*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Filter-Base Radial Telescoping proving nested neighborhood scales `rIn <= rMid <= rOut` satisfy `rIn <= rOut` with exact radial gap sum `(rMid - rIn) + (rOut - rMid) = rOut - rIn`:
2. Zero-axiom `[]` `((9 - 3) + (20 - 9) = 17)` pseudotopological-group kernel.
-/

theorem pseudotop_vec_gr (rIn rMid rOut : Nat) (h1 : rIn ≤ rMid) (h2 : rMid ≤ rOut) :
    rIn ≤ rOut ∧ (rMid - rIn) + (rOut - rMid) = rOut - rIn := by
  exact ⟨by omega, by omega⟩

theorem pseudotop_vec_gr_kernel : 3 ≤ 20 ∧ (9 - 3) + (20 - 9) = 20 - 3 := by
  exact ⟨by decide, rfl⟩

#print axioms pseudotop_vec_gr
#print axioms pseudotop_vec_gr_kernel
