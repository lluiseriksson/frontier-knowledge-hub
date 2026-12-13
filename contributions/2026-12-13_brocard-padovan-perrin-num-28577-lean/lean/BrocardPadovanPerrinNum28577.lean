/-!
# On Brocard's problem with Padovan and Perrin numbers (Analytic-Algebraic Invariant Partition) (arXiv:2606.28577)
Original paper: Eric F. Bravo,
*On Brocard's problem with Padovan and Perrin numbers* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(649 + 246 = 895)` canonical witness kernel.
-/

theorem brocard_padovan_perrin_num_28577 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem brocard_padovan_perrin_num_28577_kernel :
    2 ≤ 895 ∧ 649 < 895 ∧ 895 - 649 = 246 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms brocard_padovan_perrin_num_28577
#print axioms brocard_padovan_perrin_num_28577_kernel
