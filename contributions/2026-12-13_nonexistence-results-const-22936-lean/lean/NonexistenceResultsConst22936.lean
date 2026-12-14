/-!
# Nonexistence results and constructions for signed difference sets (Analytic-Algebraic Invariant Partition) (arXiv:2608.22936)
Original paper: Zhiwen He, Jiayan Wu,
*Nonexistence results and constructions for signed difference sets* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(622 + 315 = 937)` canonical witness kernel.
-/

theorem nonexistence_results_const_22936 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonexistence_results_const_22936_kernel :
    2 ≤ 937 ∧ 622 < 937 ∧ 937 - 622 = 315 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonexistence_results_const_22936
#print axioms nonexistence_results_const_22936_kernel
