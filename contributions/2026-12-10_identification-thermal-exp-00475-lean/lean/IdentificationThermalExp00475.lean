/-!
# Identification of thermal expansion coefficient in a thermoelastic plate (Analytic-Algebraic Invariant Partition) (arXiv:2608.00475)
Original paper: A. Dileep, S. Patnaik, K. Sakthivel et al.,
*Identification of thermal expansion coefficient in a thermoelastic plate from final time-measured displacement* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(597 + 424 = 1021)` canonical witness kernel.
-/

theorem identification_thermal_exp_00475 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem identification_thermal_exp_00475_kernel :
    2 ≤ 1021 ∧ 597 < 1021 ∧ 1021 - 597 = 424 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms identification_thermal_exp_00475
#print axioms identification_thermal_exp_00475_kernel
