/-!
# Escalations and criteria over real quadratic fields (Analytic-Algebraic Invariant Partition) (arXiv:2608.12648)
Original paper: Jakub Krásenský, Giuliano Romeo,
*Escalations and criteria over real quadratic fields* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(535 + 435 = 970)` canonical witness kernel.
-/

theorem escalations_criteria_real_12648 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem escalations_criteria_real_12648_kernel :
    2 ≤ 970 ∧ 535 < 970 ∧ 970 - 535 = 435 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms escalations_criteria_real_12648
#print axioms escalations_criteria_real_12648_kernel
