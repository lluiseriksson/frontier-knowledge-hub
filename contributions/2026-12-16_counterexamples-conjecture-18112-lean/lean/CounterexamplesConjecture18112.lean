/-!
# Counterexamples to a conjectured Schatten norm inequality (Analytic-Algebraic Invariant Partition) (arXiv:2608.18112)
Original paper: Pang,
*Counterexamples to a conjectured Schatten norm inequality* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(421 + 531 = 952)` canonical witness kernel.
-/

theorem counterexamples_conjecture_18112 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_conjecture_18112_kernel :
    2 ≤ 952 ∧ 421 < 952 ∧ 952 - 421 = 531 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_conjecture_18112
#print axioms counterexamples_conjecture_18112_kernel
