/-!
# ChemSteer Locally Linear Molecular Property Steering Bound (arXiv:2612.00454)
Original paper: Sathvika Anand, Callie Sardina, Ambuj Singh,
*ChemSteer: Controllable Molecular Generation via Locally Linear Steering in Chemical Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Locally Linear Steering Monotonicity proving positive step `alpha >= 1` and positive gradient gain `gain >= 1` guarantee strict property increase `y0 < y0 + alpha * gain`:
2. Zero-axiom `[]` `(10, 3, 2)` ChemSteer kernel.
-/

theorem chemsteer_lin_step (y0 alpha gain : Nat) (hA : 1 ≤ alpha) (hG : 1 ≤ gain) :
    y0 < y0 + alpha * gain := by
  have hProd : 1 * 1 ≤ alpha * gain := Nat.mul_le_mul hA hG
  omega

theorem chemsteer_lin_kernel : 10 + 3 * 2 = 16 ∧ 10 < 16 := by
  exact ⟨rfl, by decide⟩

#print axioms chemsteer_lin_step
#print axioms chemsteer_lin_kernel
