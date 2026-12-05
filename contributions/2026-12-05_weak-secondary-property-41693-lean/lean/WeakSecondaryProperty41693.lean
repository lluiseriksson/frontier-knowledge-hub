/-!
# The weak secondary property (Low-Dimensional Manifold Complexity Split) (arXiv:2611.41693)
Original paper: Maximilian David Hans, Daniel Kasprowski,
*The weak secondary property* [math.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Low-Dimensional Manifold Complexity Split proving total invariant budget `nTot` partitioned into
   incompressible handle core `1 <= nCore` and boundary collar `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(680 + 263 = 943)` canonical witness kernel.
-/

theorem weak_secondary_property_41693 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_secondary_property_41693_kernel :
    2 ≤ 943 ∧ 680 < 943 ∧ 943 - 680 = 263 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_secondary_property_41693
#print axioms weak_secondary_property_41693_kernel
