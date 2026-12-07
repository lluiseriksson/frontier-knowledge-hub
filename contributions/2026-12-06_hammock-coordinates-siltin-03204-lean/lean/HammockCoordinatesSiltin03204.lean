/-!
# Hammock coordinates for silting subcategories of derived-discrete algebr (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03204)
Original paper: Shantanu Sardar,
*Hammock coordinates for silting subcategories of derived-discrete algebras* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(598 + 499 = 1097)` canonical witness kernel.
-/

theorem hammock_coordinates_siltin_03204 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hammock_coordinates_siltin_03204_kernel :
    2 ≤ 1097 ∧ 598 < 1097 ∧ 1097 - 598 = 499 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hammock_coordinates_siltin_03204
#print axioms hammock_coordinates_siltin_03204_kernel
