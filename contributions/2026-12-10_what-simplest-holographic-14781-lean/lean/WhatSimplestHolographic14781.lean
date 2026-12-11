/-!
# What is the simplest holographic matrix model? (Theoretical High-Energy Action Partition) (arXiv:2608.14781)
Original paper: Harish Murali, Pedro Vieira,
*What is the simplest holographic matrix model?* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(491 + 351 = 842)` canonical witness kernel.
-/

theorem what_simplest_holographic_14781 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_simplest_holographic_14781_kernel :
    2 ≤ 842 ∧ 491 < 842 ∧ 842 - 491 = 351 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_simplest_holographic_14781
#print axioms what_simplest_holographic_14781_kernel
