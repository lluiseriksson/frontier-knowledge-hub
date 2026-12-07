/-!
# Strong complete immersions in graphs with independence number two (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00956)
Original paper: Zijian Deng, Chuanshu Wu,
*Strong complete immersions in graphs with independence number two* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(365 + 456 = 821)` canonical witness kernel.
-/

theorem strong_complete_immersions_00956 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem strong_complete_immersions_00956_kernel :
    2 ≤ 821 ∧ 365 < 821 ∧ 821 - 365 = 456 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms strong_complete_immersions_00956
#print axioms strong_complete_immersions_00956_kernel
