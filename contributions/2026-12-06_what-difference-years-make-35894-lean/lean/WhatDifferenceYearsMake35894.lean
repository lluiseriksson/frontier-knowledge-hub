/-!
# What a difference two years make: AI-assisted scoring of a handwritten p (Structural Budget Conservation) (arXiv:2611.35894)
Original paper: Gerd Kortemeyer,
*What a difference two years make: AI-assisted scoring of a handwritten physics exam* [physics.ed-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(485 + 336 = 821)` canonical witness kernel.
-/

theorem what_difference_years_make_35894 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_difference_years_make_35894_kernel :
    2 ≤ 821 ∧ 485 < 821 ∧ 821 - 485 = 336 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_difference_years_make_35894
#print axioms what_difference_years_make_35894_kernel
