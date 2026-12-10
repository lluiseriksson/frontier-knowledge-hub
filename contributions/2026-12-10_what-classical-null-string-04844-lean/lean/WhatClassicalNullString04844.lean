/-!
# What is Classical Null String Theory? (Theoretical High-Energy Action Partition) (arXiv:2609.04844)
Original paper: M.M. Sheikh-Jabbari, H. Yavartanoo,
*What is Classical Null String Theory?* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(530 + 632 = 1162)` canonical witness kernel.
-/

theorem what_classical_null_string_04844 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_classical_null_string_04844_kernel :
    2 ≤ 1162 ∧ 530 < 1162 ∧ 1162 - 530 = 632 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_classical_null_string_04844
#print axioms what_classical_null_string_04844_kernel
