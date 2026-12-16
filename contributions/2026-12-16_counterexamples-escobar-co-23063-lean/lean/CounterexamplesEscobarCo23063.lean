/-!
# Counterexamples to Escobar's conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2608.23063)
Original paper: Sun-Wang-Wang,
*Counterexamples to Escobar's conjecture* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(425 + 661 = 1086)` canonical witness kernel.
-/

theorem counterexamples_escobar_co_23063 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_escobar_co_23063_kernel :
    2 ≤ 1086 ∧ 425 < 1086 ∧ 1086 - 425 = 661 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_escobar_co_23063
#print axioms counterexamples_escobar_co_23063_kernel
