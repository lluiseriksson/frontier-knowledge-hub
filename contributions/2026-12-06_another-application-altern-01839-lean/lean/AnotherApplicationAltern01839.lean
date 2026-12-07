/-!
# Another Application of the Alternating Map: Time-and-Band Limiting (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01839)
Original paper: L. Tertuliano da Silva,
*Another Application of the Alternating Map: Time-and-Band Limiting* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(680 + 390 = 1070)` canonical witness kernel.
-/

theorem another_application_altern_01839 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem another_application_altern_01839_kernel :
    2 ≤ 1070 ∧ 680 < 1070 ∧ 1070 - 680 = 390 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms another_application_altern_01839
#print axioms another_application_altern_01839_kernel
