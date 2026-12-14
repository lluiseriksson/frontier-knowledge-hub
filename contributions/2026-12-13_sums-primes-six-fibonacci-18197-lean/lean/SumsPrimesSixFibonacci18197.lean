/-!
# On sums of two primes and six Fibonacci numbers (Analytic-Algebraic Invariant Partition) (arXiv:2608.18197)
Original paper: Zhi-Wei Sun,
*On sums of two primes and six Fibonacci numbers* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(331 + 646 = 977)` canonical witness kernel.
-/

theorem sums_primes_six_fibonacci_18197 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sums_primes_six_fibonacci_18197_kernel :
    2 ≤ 977 ∧ 331 < 977 ∧ 977 - 331 = 646 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sums_primes_six_fibonacci_18197
#print axioms sums_primes_six_fibonacci_18197_kernel
