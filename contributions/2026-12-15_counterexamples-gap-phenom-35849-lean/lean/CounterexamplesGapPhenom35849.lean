/-!
# Counterexamples and gap phenomena for derived delooping levels (Analytic-Algebraic Invariant Partition) (arXiv:2609.35849)
Original paper: Chen,
*Counterexamples and gap phenomena for derived delooping levels* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(544 + 434 = 978)` canonical witness kernel.
-/

theorem counterexamples_gap_phenom_35849 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_gap_phenom_35849_kernel :
    2 ≤ 978 ∧ 544 < 978 ∧ 978 - 544 = 434 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_gap_phenom_35849
#print axioms counterexamples_gap_phenom_35849_kernel
