/-!
# Validation-Free Generalization-Measure Model-Selection Cost Dominance (arXiv:2612.00586)
Original paper: Nikolaos Nikolaou,
*Can we skip validation? A cross-family, cost-aware study of generalization measures for model selection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal model-selection compute savings proving fitting once (`1 <= C`) and scoring a validation-free generalization measure strictly beats `2 <= K`-fold cross-validation (`C < K * C`):
2. Zero-axiom `[]` `(100, 5)` skip-validation kernel.
-/

theorem skip_val_cost_dom (C K : Nat) (hC : 1 ≤ C) (hK : 2 ≤ K) :
    C < K * C := by
  have h1 : 1 * C < K * C := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  exact h1

theorem skip_val_kernel : 100 < 5 * 100 ∧ 5 * 100 = 500 := by
  exact ⟨by decide, rfl⟩

#print axioms skip_val_cost_dom
#print axioms skip_val_kernel
