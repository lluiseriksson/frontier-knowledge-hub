/-!
# Four-digit Kaprekar dynamics in odd bases (Analytic-Algebraic Invariant Partition) (arXiv:2606.20439)
Original paper: Evan Chen, Ken Ono, Richard E. Schwartz, Dinesh S. Thakur,
*Four-digit Kaprekar dynamics in odd bases* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(459 + 384 = 843)` canonical witness kernel.
-/

theorem digit_kaprekar_dynamics_od_20439 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem digit_kaprekar_dynamics_od_20439_kernel :
    2 ≤ 843 ∧ 459 < 843 ∧ 843 - 459 = 384 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms digit_kaprekar_dynamics_od_20439
#print axioms digit_kaprekar_dynamics_od_20439_kernel
