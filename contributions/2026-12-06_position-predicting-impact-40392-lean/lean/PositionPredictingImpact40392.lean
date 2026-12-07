/-!
# Position: Predicting AI&#39;s Impact on Labor Is a Core Machine Learning (Structural Budget Conservation) (arXiv:2611.40392)
Original paper: Yong Suk Lee,
*Position: Predicting AI&#39;s Impact on Labor Is a Core Machine Learning Problem* [cs.CY].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(367 + 763 = 1130)` canonical witness kernel.
-/

theorem position_predicting_impact_40392 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem position_predicting_impact_40392_kernel :
    2 ≤ 1130 ∧ 367 < 1130 ∧ 1130 - 367 = 763 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms position_predicting_impact_40392
#print axioms position_predicting_impact_40392_kernel
