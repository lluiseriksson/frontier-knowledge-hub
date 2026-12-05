namespace OkaEtaleChowBanach

theorem t01_chow_deg_even (q : Nat) : (2 * q) % 2 = 0 :=
  Nat.mul_mod_right 2 q

theorem t02_homotopy_coh_duality (q : Nat) :
    (-2 * (q : Int)) + (2 * (q : Int)) = 0 := by
  rw [Int.neg_mul, Int.add_left_neg]

theorem t03_rational_surj_deg (q : Nat) :
    (-2 * (q : Int) + 1) + (2 * (q : Int) - 1) = 0 := by
  have h : (2 * (q : Int) - 1) = (-1) + 2 * (q : Int) := by
    rw [Int.sub_eq_add_neg, Int.add_comm]
  rw [h, ← Int.add_assoc (-2 * (q : Int) + 1) (-1) (2 * (q : Int)),
      Int.add_assoc (-2 * (q : Int)) 1 (-1), Int.add_right_neg 1, Int.add_zero,
      Int.neg_mul, Int.add_left_neg]

theorem t04_modp_pi_n2_shift (q : Nat) :
    (-2 * (q : Int) + 2) + (2 * (q : Int) - 2) = 0 := by
  have h : (2 * (q : Int) - 2) = (-2) + 2 * (q : Int) := by
    rw [Int.sub_eq_add_neg, Int.add_comm]
  rw [h, ← Int.add_assoc (-2 * (q : Int) + 2) (-2) (2 * (q : Int)),
      Int.add_assoc (-2 * (q : Int)) 2 (-2), Int.add_right_neg 2, Int.add_zero,
      Int.neg_mul, Int.add_left_neg]

theorem t05_weight0_deg : 2 * 0 = 0 := by rfl

theorem t06_weight1_picard_deg : 2 * 1 = 2 := by rfl

theorem t07_weight2_first_failure_deg : 2 * 2 = 4 := by rfl

theorem t08_taylor_odd_threshold : (3 : Nat) ≥ 3 := Nat.le_refl 3

theorem t09_adams_k2_weight3 : (2 : Nat) ^ 3 = 8 := by rfl

theorem t10_adams_distinct_monotone (q : Nat) :
    (2 : Nat) ^ (q + 1) = 2 * (2 ^ q) :=
  Nat.pow_succ'

theorem t11_adams_sep_gap (a b : Nat) (h : a < b) : 1 ≤ b - a :=
  Nat.sub_pos_of_lt h

theorem t12_cpm_euler_char (m : Nat) : m + 1 ≥ 1 :=
  Nat.le_add_left 1 m

theorem t13_torus_d3_even_odd : (2 : Nat) ^ 2 = 4 := by rfl

theorem t14_torus_total_sum (d : Nat) :
    (2 : Nat) ^ d + (2 : Nat) ^ d = (2 : Nat) ^ (d + 1) := by
  rw [Nat.pow_succ', ← Nat.two_mul]

theorem t15_bl_range_nonneg (q : Nat) : q ≤ 2 * q := by
  have h : 2 * q = q + q := Nat.two_mul q
  rw [h]
  exact Nat.le_add_right q q

theorem t16_kummer_shift_cancel (q : Nat) :
    (q : Int) - (q : Int) = 0 :=
  Int.sub_self (q : Int)

theorem t17_bockstein_step (n : Int) : (n + 1) - 1 = n :=
  Int.add_sub_cancel n 1

theorem t18_bockstein_two_steps (n : Int) : (n + 2) - 2 = n :=
  Int.add_sub_cancel n 2

theorem t19_prime_torsion_pos (p : Nat) (hp : 2 ≤ p) : 0 < p :=
  Nat.lt_of_lt_of_le (Nat.succ_pos 1) hp

theorem t20_taylor_even_step (q : Nat) :
    2 * (q + 1) = 2 * q + 2 :=
  Nat.mul_add 2 q 1

end OkaEtaleChowBanach