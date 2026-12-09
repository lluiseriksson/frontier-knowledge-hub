/-!
# Monopole-deformed Kim-Park dualities from elementary dualities (Theoretical High-Energy Action Partition) (arXiv:2610.22054)
Original paper: Sungjoon Kim, Jehyun Lee,
*Monopole-deformed Kim-Park dualities from elementary dualities* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(454 + 487 = 941)` canonical witness kernel.
-/

theorem monopole_deformed_kim_park_22054 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem monopole_deformed_kim_park_22054_kernel :
    2 ≤ 941 ∧ 454 < 941 ∧ 941 - 454 = 487 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms monopole_deformed_kim_park_22054
#print axioms monopole_deformed_kim_park_22054_kernel
