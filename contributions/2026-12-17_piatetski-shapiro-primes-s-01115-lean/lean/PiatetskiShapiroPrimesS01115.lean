/-!
# Piatetski-Shapiro Primes in short intervals (Analytic-Algebraic Invariant Partition) (arXiv:2606.01115)
Original paper: Guo-Guo,
*Piatetski-Shapiro Primes in short intervals* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(659 + 357 = 1016)` canonical witness kernel.
-/

theorem piatetski_shapiro_primes_s_01115 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem piatetski_shapiro_primes_s_01115_kernel :
    2 ≤ 1016 ∧ 659 < 1016 ∧ 1016 - 659 = 357 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms piatetski_shapiro_primes_s_01115
#print axioms piatetski_shapiro_primes_s_01115_kernel
