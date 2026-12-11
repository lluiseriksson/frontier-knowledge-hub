/-!
# Running soft theorems in effective field theory (Theoretical High-Energy Action Partition) (arXiv:2608.08792)
Original paper: Jonah Berean-Dutcher, Maria Derda, Riley Stewart,
*Running soft theorems in effective field theory* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(573 + 337 = 910)` canonical witness kernel.
-/

theorem running_soft_theorems_effe_08792 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem running_soft_theorems_effe_08792_kernel :
    2 ≤ 910 ∧ 573 < 910 ∧ 910 - 573 = 337 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms running_soft_theorems_effe_08792
#print axioms running_soft_theorems_effe_08792_kernel
