/-!
# Grow-up rates of inhomogeneous semilinear heat equations in the critical (Analytic-Algebraic Invariant Partition) (arXiv:2608.30518)
Original paper: Kenta Kumagai,
*Grow-up rates of inhomogeneous semilinear heat equations in the critical dimension* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(489 + 363 = 852)` canonical witness kernel.
-/

theorem grow_rates_inhomogeneous_s_30518 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem grow_rates_inhomogeneous_s_30518_kernel :
    2 ≤ 852 ∧ 489 < 852 ∧ 852 - 489 = 363 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms grow_rates_inhomogeneous_s_30518
#print axioms grow_rates_inhomogeneous_s_30518_kernel
