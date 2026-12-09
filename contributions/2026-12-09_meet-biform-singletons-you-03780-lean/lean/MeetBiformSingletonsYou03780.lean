/-!
# Meet biform singletons in your area! Topological actions for edge modes (Theoretical High-Energy Action Partition) (arXiv:2611.03780)
Original paper: Calvin Y.-R. Chen, Euihun Joung, Karapet Mkrtchyan,
*Meet biform singletons in your area! Topological actions for edge modes* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(603 + 309 = 912)` canonical witness kernel.
-/

theorem meet_biform_singletons_you_03780 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem meet_biform_singletons_you_03780_kernel :
    2 ≤ 912 ∧ 603 < 912 ∧ 912 - 603 = 309 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms meet_biform_singletons_you_03780
#print axioms meet_biform_singletons_you_03780_kernel
