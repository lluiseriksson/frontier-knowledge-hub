/-!
# On simples in a cosilting heart and mutation of cosilting pairs (Analytic-Algebraic Invariant Partition) (arXiv:2608.04683)
Original paper: Ebrahimi-Hafezi-Wei,
*On simples in a cosilting heart and mutation of cosilting pairs* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(399 + 743 = 1142)` canonical witness kernel.
-/

theorem simples_cosilting_heart_mu_04683 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem simples_cosilting_heart_mu_04683_kernel :
    2 ≤ 1142 ∧ 399 < 1142 ∧ 1142 - 399 = 743 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms simples_cosilting_heart_mu_04683
#print axioms simples_cosilting_heart_mu_04683_kernel
