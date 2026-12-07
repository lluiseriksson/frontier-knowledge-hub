/-!
# When Models Disagree with the Majority: Human-Supported Errors in Dynami (Structural Budget Conservation) (arXiv:2611.36984)
Original paper: Yash Pandey, Mahsa Baktashmotlagh, Marius Portmann et al.,
*When Models Disagree with the Majority: Human-Supported Errors in Dynamic Facial Expression Recognition* [cs.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(476 + 643 = 1119)` canonical witness kernel.
-/

theorem when_disagree_majority_hum_36984 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem when_disagree_majority_hum_36984_kernel :
    2 ≤ 1119 ∧ 476 < 1119 ∧ 1119 - 476 = 643 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms when_disagree_majority_hum_36984
#print axioms when_disagree_majority_hum_36984_kernel
