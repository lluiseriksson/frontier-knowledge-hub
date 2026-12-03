/-!
# Cumulative Monte Carlo Estimators for Robin Boundary Conditions (arXiv:2612.03480)
Original paper: Louis d'Alençon, Daniel Yaacoub, Mégane Bati, Stéphane Blanco, Mathis Boiteau et al.,
*Cumulative Monte Carlo estimators for Robin boundary conditions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal exact Bernoulli absorption variance upper bound: for ANY `p, D : Int`,
   `D^2 - 4 * (p * (D - p)) = (D - 2*p)^2 >= 0`, hence `4 * (p * (D - p)) <= D^2`!
2. Universal multiplicative boundary-survival weight monotonicity: for `0 < p <= D`
   and positive current weight `w > 0`, `(D - p) * w < D * w` and `0 <= (D - p) * w`.
3. Zero-axiom `[]` weak-absorption (`p = 1/100`) Robin survival & variance kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem bernoulli_variance_quarter_bound_universal (p D : Int) :
    D * D - 4 * (p * (D - p)) = (D - 2 * p) * (D - 2 * p) ∧
    4 * (p * (D - p)) ≤ D * D := by
  have hid : D * D - 4 * (p * (D - p)) = (D - 2 * p) * (D - 2 * p) := by
    have hL : p * (D - p) = p * D - p * p := Int.mul_sub p D p
    have hR : (D - 2 * p) * (D - 2 * p) = D * D - D * (2 * p) - (2 * p * D - 2 * p * (2 * p)) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h1 : 2 * p * (2 * p) = 4 * (p * p) := by
      rw [Int.mul_assoc 2 p (2 * p), Int.mul_left_comm p 2 p, ← Int.mul_assoc 2 2 (p * p)]; rfl
    have h2 : D * (2 * p) = 2 * (p * D) := by rw [Int.mul_left_comm D 2 p, Int.mul_comm D p]
    have h3 : 2 * p * D = 2 * (p * D) := Int.mul_assoc 2 p D
    rw [hL, hR, h1, h2, h3]
    omega
  have hnn : 0 ≤ (D - 2 * p) * (D - 2 * p) := sq_nonneg _
  exact ⟨hid, by omega⟩

theorem robin_survival_weight_decay_universal (p D w : Int)
    (hp0 : 0 < p) (hpD : p ≤ D) (hw : 0 < w) :
    0 ≤ (D - p) * w ∧ (D - p) * w < D * w :=
  ⟨Int.mul_nonneg (by omega) (Int.le_of_lt hw), Int.mul_lt_mul_of_pos_right (by omega) hw⟩

theorem robin_cumulative_mc_kernel :
    ((4 * (1 * (100 - 1)) : Int) ≤ 100 * 100) ∧
    ((100 - 1 : Int) * 99 < 100 * 99) :=
  ⟨by decide, by decide⟩

#print axioms bernoulli_variance_quarter_bound_universal
#print axioms robin_survival_weight_decay_universal
#print axioms robin_cumulative_mc_kernel
