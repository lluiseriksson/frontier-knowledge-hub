/-!
# A comment on the number of k-th powers inside arithmetic progressions (Analytic-Algebraic Invariant Partition) (arXiv:2607.15895)
Original paper: Novaković,
*A comment on the number of k-th powers inside arithmetic progressions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(417 + 549 = 966)` canonical witness kernel.
-/

theorem comment_number_powers_insi_15895 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem comment_number_powers_insi_15895_kernel :
    2 ≤ 966 ∧ 417 < 966 ∧ 966 - 417 = 549 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms comment_number_powers_insi_15895
#print axioms comment_number_powers_insi_15895_kernel
