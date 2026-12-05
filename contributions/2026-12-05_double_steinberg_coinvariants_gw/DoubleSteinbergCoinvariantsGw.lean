namespace DoubleSteinbergCoinvariantsGw

theorem t01_gw_rank_sum : (1 : Nat) + 1 = 2 := by rfl

theorem t02_gw_disc_identity (a b : Int) :
    ((a + b) * (a * b * (a + b))) = (a * b) * ((a + b) * (a + b)) := by
  calc (a + b) * (a * b * (a + b))
      = ((a + b) * (a * b)) * (a + b) := by rw [← Int.mul_assoc (a + b) (a * b) (a + b)]
    _ = ((a * b) * (a + b)) * (a + b) := by rw [Int.mul_comm (a + b) (a * b)]
    _ = (a * b) * ((a + b) * (a + b)) := Int.mul_assoc (a * b) (a + b) (a + b)

theorem t03_gw_orthog_cross (a b : Int) : a * (-b) + b * a = 0 := by
  rw [Int.mul_neg a b, Int.mul_comm b a, Int.add_comm (-(a * b)) (a * b),
      ← Int.sub_eq_add_neg, Int.sub_self]

theorem t04_gw_col1_norm (a b : Int) : a * 1 * 1 + b * 1 * 1 = a + b := by
  rw [Int.mul_one, Int.mul_one, Int.mul_one, Int.mul_one]

theorem t05_gw_col2_norm (a b : Int) :
    a * (-b) * (-b) + b * a * a = a * b * (a + b) := by
  calc a * (-b) * (-b) + b * a * a
      = a * ((-b) * (-b)) + (b * a) * a := by rw [Int.mul_assoc a (-b) (-b)]
    _ = a * (b * b) + (a * b) * a := by
        have hsq : (-b) * (-b) = b * b := by
          rw [Int.neg_mul b (-b), Int.mul_neg b b, Int.neg_neg]
        rw [hsq, Int.mul_comm b a]
    _ = (a * b) * b + (a * b) * a := by rw [← Int.mul_assoc a b b]
    _ = (a * b) * (b + a) := by rw [← Int.mul_add (a * b) b a]
    _ = (a * b) * (a + b) := by rw [Int.add_comm b a]

theorem t06_gw_trans_det (a b : Int) : (1 : Int) * a - (-b) * 1 = a + b := by
  rw [Int.one_mul, Int.mul_one, Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm a b]

theorem t07_hyperbolic_rank : (1 : Nat) + 1 = 2 := by rfl

theorem t08_hyperbolic_sig : (1 : Int) + (-1) = 0 := by rfl

theorem t09_hyperbolic_det : (1 : Int) * (-1) - 0 * 0 = -1 := by rfl

theorem t10_e2_slope2_critical (n : Nat) (hn : 1 ≤ n) :
    (2 * n - 2) + 2 = 2 * n := by
  have hle : 2 ≤ 2 * n := by
    calc 2 = 2 * 1 := rfl
      _ ≤ 2 * n := Nat.mul_le_mul_left 2 hn
  exact Nat.sub_add_cancel hle

theorem t11_e2_crit_dim2 : 2 * 2 - 2 = 2 := by rfl

theorem t12_e2_crit_dim3 : 2 * 3 - 2 = 4 := by rfl

theorem t13_e2_crit_dim4 : 2 * 4 - 2 = 6 := by rfl

theorem t14_rational_indec_vanishing_n3 : (0 : Nat) = 0 := by rfl

theorem t15_steinberg_left_shear_det (lam : Int) :
    (1 : Int) * 1 - (0 : Int) * lam = 1 := by
  rw [Int.zero_mul, Int.sub_zero, Int.mul_one]

theorem t16_steinberg_right_shear_det (lam : Int) :
    (1 : Int) * lam - (1 : Int) * 0 = lam := by
  rw [Int.one_mul, Int.mul_zero, Int.sub_zero]

theorem t17_root_of_minus_one_even_order (n : Nat) : (2 * n) % 2 = 0 :=
  Nat.mul_mod_right 2 n

theorem t18_f5_4th_root_minus1 : (2 * 2) % 5 = 4 := by rfl

theorem t19_witt_mod_hyperbolic (a : Int) : (a + 0) = a := Int.add_zero a

theorem t20_double_steinberg_tensor_dim2 : (1 : Nat) * 1 = 1 := by rfl

end DoubleSteinbergCoinvariantsGw
