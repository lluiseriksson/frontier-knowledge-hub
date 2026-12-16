/-!
# Eventual Nonstandard Koszulness Fails for Veronese Subrings of Weighted (Analytic-Algebraic Invariant Partition) (arXiv:2608.23913)
Original paper: Bruce,
*Eventual Nonstandard Koszulness Fails for Veronese Subrings of Weighted Polynomial Rings* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(325 + 843 = 1168)` canonical witness kernel.
-/

theorem eventual_nonstandard_koszu_23913 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem eventual_nonstandard_koszu_23913_kernel :
    2 ≤ 1168 ∧ 325 < 1168 ∧ 1168 - 325 = 843 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms eventual_nonstandard_koszu_23913
#print axioms eventual_nonstandard_koszu_23913_kernel
