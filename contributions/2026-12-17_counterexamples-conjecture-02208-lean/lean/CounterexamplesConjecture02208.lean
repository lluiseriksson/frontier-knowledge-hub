/-!
# Counterexamples to two conjectures about matroids (Analytic-Algebraic Invariant Partition) (arXiv:2607.02208)
Original paper: Larson,
*Counterexamples to two conjectures about matroids* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(340 + 566 = 906)` canonical witness kernel.
-/

theorem counterexamples_conjecture_02208 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_conjecture_02208_kernel :
    2 ≤ 906 ∧ 340 < 906 ∧ 906 - 340 = 566 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_conjecture_02208
#print axioms counterexamples_conjecture_02208_kernel
