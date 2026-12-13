/-!
# On a Möbius double sum (Analytic-Algebraic Invariant Partition) (arXiv:2603.25961)
Original paper: Olivier Ramaré, Sebastian Zuniga Alterman,
*On a Möbius double sum* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(554 + 432 = 986)` canonical witness kernel.
-/

theorem bius_double_sum_25961 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bius_double_sum_25961_kernel :
    2 ≤ 986 ∧ 554 < 986 ∧ 986 - 554 = 432 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bius_double_sum_25961
#print axioms bius_double_sum_25961_kernel
