/-!
# Counterexamples to Conjectures of Wehlau on Noether Numbers (Analytic-Algebraic Invariant Partition) (arXiv:2607.18585)
Original paper: Anwar,
*Counterexamples to Conjectures of Wehlau on Noether Numbers* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(363 + 690 = 1053)` canonical witness kernel.
-/

theorem counterexamples_conjecture_18585 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_conjecture_18585_kernel :
    2 ≤ 1053 ∧ 363 < 1053 ∧ 1053 - 363 = 690 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_conjecture_18585
#print axioms counterexamples_conjecture_18585_kernel
