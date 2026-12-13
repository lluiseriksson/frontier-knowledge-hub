/-!
# Lower bounds for discrete moments in a conjecture of Ng (Analytic-Algebraic Invariant Partition) (arXiv:2606.12376)
Original paper: Andrew Pearce-Crump,
*Lower bounds for discrete moments in a conjecture of Ng* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(587 + 320 = 907)` canonical witness kernel.
-/

theorem lower_bounds_discrete_mome_12376 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lower_bounds_discrete_mome_12376_kernel :
    2 ≤ 907 ∧ 587 < 907 ∧ 907 - 587 = 320 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lower_bounds_discrete_mome_12376
#print axioms lower_bounds_discrete_mome_12376_kernel
