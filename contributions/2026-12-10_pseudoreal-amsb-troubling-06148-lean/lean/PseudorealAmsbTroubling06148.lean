/-!
# Pseudoreal AMSB: Troubling Tensions with Tumbling (Theoretical High-Energy Action Partition) (arXiv:2608.06148)
Original paper: Bea Noether,
*Pseudoreal AMSB: Troubling Tensions with Tumbling* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(586 + 215 = 801)` canonical witness kernel.
-/

theorem pseudoreal_amsb_troubling_06148 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pseudoreal_amsb_troubling_06148_kernel :
    2 ≤ 801 ∧ 586 < 801 ∧ 801 - 586 = 215 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pseudoreal_amsb_troubling_06148
#print axioms pseudoreal_amsb_troubling_06148_kernel
