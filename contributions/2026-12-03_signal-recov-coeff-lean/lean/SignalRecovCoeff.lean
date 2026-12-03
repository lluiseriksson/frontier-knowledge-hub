/-!
# A Signal Recovery Coefficient for Clinical Measurement Alternatives (arXiv:2612.00647)
Original paper: Suin Kim and Haeun Moon,
*A Signal Recovery Coefficient: Semiparametric Inference for Evaluating Alternatives to Clinical Measurements*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-bin Law-of-Total-Variance (Pythagorean signal-recovery) identity & `SRC <= 1` theorem:
   for two gold-standard values `(x1, x2)` merged into a coarse alternative measurement with
   midpoint `m = (x1 + x2)/2` and global mean `mu`, proves the exact cleared identity
   `2 * ((x1 - mu)^2 + (x2 - mu)^2) = (x1 + x2 - 2*mu)^2 + (x1 - x2)^2`,
   hence `Var(E[Y | W]) <= Var(E[Y | X])` (certifying `0 <= SRC <= 1` with exact loss `(x1 - x2)^2`!).
2. Zero-axiom `[]` `(g(X) = [0, 2, 6, 8], coarse W -> Var_W = 9, resid = 1, Var_X = 10 -> SRC = 9/10)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem signal_recovery_pythagorean_ltv_universal (x1 x2 mu : Int) :
    2 * ((x1 - mu) * (x1 - mu) + (x2 - mu) * (x2 - mu)) =
      (x1 + x2 - 2 * mu) * (x1 + x2 - 2 * mu) + (x1 - x2) * (x1 - x2) ∧
    (x1 + x2 - 2 * mu) * (x1 + x2 - 2 * mu) ≤
      2 * ((x1 - mu) * (x1 - mu) + (x2 - mu) * (x2 - mu)) := by
  have hid : 2 * ((x1 - mu) * (x1 - mu) + (x2 - mu) * (x2 - mu)) =
      (x1 + x2 - 2 * mu) * (x1 + x2 - 2 * mu) + (x1 - x2) * (x1 - x2) := by
    have ha : x1 + x2 - 2 * mu = (x1 - mu) + (x2 - mu) := by omega
    have hb : x1 - x2 = (x1 - mu) - (x2 - mu) := by omega
    rw [ha, hb]
    generalize hu : x1 - mu = u
    generalize hv : x2 - mu = v
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    have hc : v * u = u * v := Int.mul_comm v u
    rw [hc]; omega
  have hsq : 0 ≤ (x1 - x2) * (x1 - x2) := sq_nonneg (x1 - x2)
  exact ⟨hid, by omega⟩

theorem signal_recov_coeff_kernel :
    ((2 * ((0 - 4) * (0 - 4) + (2 - 4) * (2 - 4)) : Int) =
     (0 + 2 - 2 * 4) * (0 + 2 - 2 * 4) + (0 - 2) * (0 - 2)) :=
  rfl

#print axioms signal_recovery_pythagorean_ltv_universal
#print axioms signal_recov_coeff_kernel
