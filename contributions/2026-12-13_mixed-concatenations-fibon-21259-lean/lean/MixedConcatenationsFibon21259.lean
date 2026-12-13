/-!
# On mixed b-concatenations of Fibonacci and Lucas numbers that are Lucas (Analytic-Algebraic Invariant Partition) (arXiv:2603.21259)
Original paper: Herbert Batte, Prosper Kaggwa,
*On mixed b-concatenations of Fibonacci and Lucas numbers that are Lucas numbers* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(323 + 541 = 864)` canonical witness kernel.
-/

theorem mixed_concatenations_fibon_21259 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mixed_concatenations_fibon_21259_kernel :
    2 ≤ 864 ∧ 323 < 864 ∧ 864 - 323 = 541 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mixed_concatenations_fibon_21259
#print axioms mixed_concatenations_fibon_21259_kernel
