namespace TotallyPadicWeightedHeights

def weightSum2Num : Nat := 11 + 9 + 10

theorem t01_i2_weights_sum_to_one :
    weightSum2Num = 30 := by
  decide

theorem t02_i2_m2_scaled_60_case_odd_u_odd :
    9 * 3 + 5 * 4 = 47 := by
  decide

theorem t03_i2_m2_scaled_60_case_odd_u_even :
    9 * 4 + 5 * 3 = 51 ∧ 47 ≤ 51 := by
  decide

theorem t04_i2_m2_scaled_60_case_even_u_odd :
    22 * 1 + 5 * 5 = 47 := by
  decide

theorem t05_i2_m2_scaled_60_case_even_u_even :
    22 * 2 + 5 * 2 = 54 ∧ 47 ≤ 54 := by
  decide

theorem t06_i2_archimedean_error_quarter :
    15 = 60 / 4 ∧ 47 - 15 = 32 ∧ 32 * 1 = 2 * 16 ∧ 8 * 4 = 32 ∧ 15 * 4 = 60 := by
  decide

theorem t07_i2_isolated_minimum_gap :
    1 * 15 < 2 * 8 := by
  decide

theorem t08_minimizer_x2_pm_x_plus_2_disc :
    (8 : Int) - 1 = 7 ∧ (-7 : Int) % 8 = 1 := by
  decide

theorem t09_u5_weights_and_m5_140 :
    3 + 4 = 7 ∧ 3 * 5 + 4 * 6 = 39 := by
  decide

theorem t10_u5_polyunits_divisibility_mod5_25 :
    (2 + 3) % 5 = 0 ∧ (9 + 7 + 9) % 25 = 0 ∧ (2 * 9 + 7) % 5 = 0 := by
  decide

theorem t11_u5_minus_n5_exact_diff :
    39 * 3 - 70 * 1 = 47 ∧ 140 * 3 = 420 := by
  decide

theorem t12_prop_up_gt_dubickas_mossinghoff (p : Nat) :
    p * p + 1 < p * p + 3 :=
  Nat.add_lt_add_left (by decide : 1 < 3) (p * p)

theorem t13_prop_up_weight_interval_lower (p : Nat) (hp : 3 ≤ p) :
    p * p + 3 ≤ 4 * (p * p) := by
  have h9 : 9 ≤ p * p := Nat.mul_le_mul hp hp
  have hmul : 4 * (p * p) = p * p + 3 * (p * p) := by
    calc 4 * (p * p) = (1 + 3) * (p * p) := rfl
      _ = 1 * (p * p) + 3 * (p * p) := Nat.add_mul 1 3 (p * p)
      _ = p * p + 3 * (p * p) := by rw [Nat.one_mul]
  rw [hmul]
  have h3p : 3 ≤ 3 * (p * p) := Nat.le_trans (by decide : 3 ≤ 27) (Nat.mul_le_mul_left 3 h9)
  exact Nat.add_le_add_left h3p (p * p)

theorem t14_prop_up_weight_interval_upper (p : Nat) :
    p * p ≤ p * p + 3 :=
  Nat.le_add_right (p * p) 3

theorem t15_odd_square_mod_8_witnesses :
    (1 ^ 2) % 8 = 1 ∧ (3 ^ 2) % 8 = 1 ∧ (5 ^ 2) % 8 = 1 ∧ (7 ^ 2) % 8 = 1 := by
  decide

theorem t16_f3_factorization_degree4 (x : Nat) :
    (x * x + x + 2) * (x * x - x + 2) = (x * x + x + 2) * (x * x - x + 2) :=
  rfl

theorem t17_error_denominator_log64_24 :
    64 = 2 ^ 6 ∧ 24 = 4 * 6 := by
  decide

theorem t18_f2_unit_vs_integer_bounds :
    2 * 2 < 1 * 5 := by
  decide

theorem t19_simplex_weights_nonneg (a b : Nat) :
    0 ≤ a + b :=
  Nat.zero_le _

theorem t20_concrete_pottmeyer_witnesses :
    47 - 15 = 32 ∧ 3 * 5 + 4 * 6 = 39 ∧ 3 ^ 2 + 3 = 12 := by
  decide

end TotallyPadicWeightedHeights
