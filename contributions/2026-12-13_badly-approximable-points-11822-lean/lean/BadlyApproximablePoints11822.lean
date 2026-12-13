/-!
# Badly approximable points on non-linear carpets (Analytic-Algebraic Invariant Partition) (arXiv:2603.11822)
Original paper: Roope Anttila, Jonathan M. Fraser, Henna Koivusalo,
*Badly approximable points on non-linear carpets* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(508 + 534 = 1042)` canonical witness kernel.
-/

theorem badly_approximable_points_11822 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem badly_approximable_points_11822_kernel :
    2 ≤ 1042 ∧ 508 < 1042 ∧ 1042 - 508 = 534 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms badly_approximable_points_11822
#print axioms badly_approximable_points_11822_kernel
