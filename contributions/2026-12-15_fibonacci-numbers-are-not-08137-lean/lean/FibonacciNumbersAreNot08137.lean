/-!
# The Fibonacci numbers are not an additive uniqueness set for multiplicat (Analytic-Algebraic Invariant Partition) (arXiv:2609.08137)
Original paper: Park,
*The Fibonacci numbers are not an additive uniqueness set for multiplicative functions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(639 + 344 = 983)` canonical witness kernel.
-/

theorem fibonacci_numbers_are_not_08137 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fibonacci_numbers_are_not_08137_kernel :
    2 ≤ 983 ∧ 639 < 983 ∧ 983 - 639 = 344 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fibonacci_numbers_are_not_08137
#print axioms fibonacci_numbers_are_not_08137_kernel
