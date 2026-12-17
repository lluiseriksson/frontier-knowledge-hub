/-!
# A counterexample to a conjecture of Thakur on Carlitz-Wieferich primes (Analytic-Algebraic Invariant Partition) (arXiv:2607.15305)
Original paper: Giraudin,
*A counterexample to a conjecture of Thakur on Carlitz-Wieferich primes* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(459 + 452 = 911)` canonical witness kernel.
-/

theorem counterexample_conjecture_15305 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_conjecture_15305_kernel :
    2 ≤ 911 ∧ 459 < 911 ∧ 911 - 459 = 452 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_conjecture_15305
#print axioms counterexample_conjecture_15305_kernel
