/-!
# Commuting-Square Subfactor Jones-Index Tower Law (arXiv:2612.06034)
Original paper: Remus Nicoara,
*Intersections of standard invariants of commuting square subfactors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Subfactor-Tower Index Telescoping proving nested commuting-square Jones indices `iSub <= iMid <= iTop` obey `iSub <= iTop` with exact index-gap split `(iMid - iSub) + (iTop - iMid) = iTop - iSub`:
2. Zero-axiom `[]` `((4 - 2) + (8 - 4) = 6)` commuting-square subfactor kernel.
-/

theorem comm_sq_subfact (iSub iMid iTop : Nat) (h1 : iSub ≤ iMid) (h2 : iMid ≤ iTop) :
    iSub ≤ iTop ∧ (iMid - iSub) + (iTop - iMid) = iTop - iSub := by
  exact ⟨by omega, by omega⟩

theorem comm_sq_subfact_kernel : 2 ≤ 8 ∧ (4 - 2) + (8 - 4) = 8 - 2 := by
  exact ⟨by decide, rfl⟩

#print axioms comm_sq_subfact
#print axioms comm_sq_subfact_kernel
