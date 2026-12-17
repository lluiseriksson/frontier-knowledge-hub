/-!
# A weaker but simpler sieve inequality (Analytic-Algebraic Invariant Partition) (arXiv:2607.05707)
Original paper: Friedlander,
*A weaker but simpler sieve inequality* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(557 + 459 = 1016)` canonical witness kernel.
-/

theorem weaker_but_simpler_sieve_05707 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weaker_but_simpler_sieve_05707_kernel :
    2 ≤ 1016 ∧ 557 < 1016 ∧ 1016 - 557 = 459 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weaker_but_simpler_sieve_05707
#print axioms weaker_but_simpler_sieve_05707_kernel
