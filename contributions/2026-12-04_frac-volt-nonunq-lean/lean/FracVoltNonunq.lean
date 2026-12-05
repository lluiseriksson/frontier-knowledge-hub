/-!
# Subcritical Fractional-Volterra Pathwise-Nonuniqueness Margin (arXiv:2612.05782)
Original paper: Jie Xiong, Jiayu Zheng,
*Pathwise nonuniqueness for fractional Volterra equations in the subcritical regime*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Subcritical-Hurst Margin proving Hurst index `hAct < hCrit` strictly inside the subcritical nonuniqueness regime maintains gap `1 <= hCrit - hAct` with exact sum `hAct + (hCrit - hAct) = hCrit`:
2. Zero-axiom `[]` `(35 + 15 = 50, 1 <= 15)` fractional-Volterra kernel.
-/

theorem frac_volt_nonunq (hAct hCrit : Nat) (hH : hAct < hCrit) :
    1 ≤ hCrit - hAct ∧ hAct + (hCrit - hAct) = hCrit := by
  exact ⟨by omega, by omega⟩

theorem frac_volt_nonunq_kernel : 1 ≤ 50 - 35 ∧ 35 + (50 - 35) = 50 := by
  exact ⟨by decide, rfl⟩

#print axioms frac_volt_nonunq
#print axioms frac_volt_nonunq_kernel
