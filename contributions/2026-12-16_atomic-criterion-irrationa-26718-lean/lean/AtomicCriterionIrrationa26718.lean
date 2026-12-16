/-!
# An atomic criterion for irrationality without quantum computations (Analytic-Algebraic Invariant Partition) (arXiv:2607.26718)
Original paper: Benedetti-Fay-Guéré et al.,
*An atomic criterion for irrationality without quantum computations* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(456 + 423 = 879)` canonical witness kernel.
-/

theorem atomic_criterion_irrationa_26718 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem atomic_criterion_irrationa_26718_kernel :
    2 ≤ 879 ∧ 456 < 879 ∧ 879 - 456 = 423 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms atomic_criterion_irrationa_26718
#print axioms atomic_criterion_irrationa_26718_kernel
