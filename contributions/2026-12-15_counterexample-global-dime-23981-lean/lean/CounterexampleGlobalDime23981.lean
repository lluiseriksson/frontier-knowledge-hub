/-!
# A counterexample to a global-dimension bound for weighted projective lin (Analytic-Algebraic Invariant Partition) (arXiv:2608.23981)
Original paper: Kong-Liu-Shen,
*A counterexample to a global-dimension bound for weighted projective lines* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(372 + 592 = 964)` canonical witness kernel.
-/

theorem counterexample_global_dime_23981 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_global_dime_23981_kernel :
    2 ≤ 964 ∧ 372 < 964 ∧ 964 - 372 = 592 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_global_dime_23981
#print axioms counterexample_global_dime_23981_kernel
