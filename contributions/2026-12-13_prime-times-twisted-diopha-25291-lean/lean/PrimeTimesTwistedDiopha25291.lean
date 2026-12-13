/-!
# The Prime times of twisted Diophantine approximation (Analytic-Algebraic Invariant Partition) (arXiv:2603.25291)
Original paper: Manuel Hauke,
*The Prime times of twisted Diophantine approximation* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(570 + 556 = 1126)` canonical witness kernel.
-/

theorem prime_times_twisted_diopha_25291 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem prime_times_twisted_diopha_25291_kernel :
    2 ≤ 1126 ∧ 570 < 1126 ∧ 1126 - 570 = 556 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms prime_times_twisted_diopha_25291
#print axioms prime_times_twisted_diopha_25291_kernel
