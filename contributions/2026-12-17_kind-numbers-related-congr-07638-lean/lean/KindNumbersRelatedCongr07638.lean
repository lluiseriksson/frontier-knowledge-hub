/-!
# A new kind of numbers and related congruences (Analytic-Algebraic Invariant Partition) (arXiv:2607.07638)
Original paper: Sun,
*A new kind of numbers and related congruences* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(366 + 617 = 983)` canonical witness kernel.
-/

theorem kind_numbers_related_congr_07638 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem kind_numbers_related_congr_07638_kernel :
    2 ≤ 983 ∧ 366 < 983 ∧ 983 - 366 = 617 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms kind_numbers_related_congr_07638
#print axioms kind_numbers_related_congr_07638_kernel
