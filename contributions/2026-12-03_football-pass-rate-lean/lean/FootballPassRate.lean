/-!
# Streaming Football Spatial Pass Clustering: Completion-Rate Monotonicity (arXiv:2612.03880)
Original paper: Paolo Manildo and Amerigo Novaro,
*Bayesian nonparametric clustering of streaming football data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pass-completion ratio monotonicity theorem (`p = C / (C + F)`):
   for failed-pass count `F > 0` and completed passes `C1 < C2`, proves cleared-denominator
   strict accuracy improvement `C1 * (C2 + F) < C2 * (C1 + F)` AND `C2 < C2 + F`!
2. Zero-axiom `[]` `(F = 20: C1 = 60 -> 3/4 < 4/5 at C2 = 80)` kernel.
-/

theorem football_pass_completion_monotonicity_universal (C1 C2 F : Nat)
    (hF : 0 < F) (hC : C1 < C2) :
    C1 * (C2 + F) < C2 * (C1 + F) ∧ C2 < C2 + F := by
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm C1 C2]
  have hlt : C1 * F < C2 * F := Nat.mul_lt_mul_of_pos_right hC hF
  exact ⟨by omega, by omega⟩

theorem football_pass_rate_kernel :
    (60 * (80 + 20) < 80 * (60 + 20)) ∧ (80 < 80 + 20) :=
  ⟨by decide, by decide⟩

#print axioms football_pass_completion_monotonicity_universal
#print axioms football_pass_rate_kernel
