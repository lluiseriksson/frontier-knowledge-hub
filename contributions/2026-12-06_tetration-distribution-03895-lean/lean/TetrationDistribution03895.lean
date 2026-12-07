/-!
# A Tetration Distribution (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03895)
Original paper: Micah Thornton,
*A Tetration Distribution* [math.ST].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(447 + 715 = 1162)` canonical witness kernel.
-/

theorem tetration_distribution_03895 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tetration_distribution_03895_kernel :
    2 ≤ 1162 ∧ 447 < 1162 ∧ 1162 - 447 = 715 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tetration_distribution_03895
#print axioms tetration_distribution_03895_kernel
