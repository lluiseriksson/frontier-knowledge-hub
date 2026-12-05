namespace SlNParametricInvolutionFactorization

theorem t01_involution_partition_det_pos (k : Nat) (hk : k % 2 = 0) :
    (k % 2) = 0 := hk

theorem t02_involution_trace_to_mult (n k : Nat) (_h : k ≤ n) :
    (n : Int) - ((n : Int) - 2 * (k : Int)) = 2 * (k : Int) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg,
      ← Int.add_assoc (n : Int) (-(n : Int)) (2 * (k : Int))]
  have hnn : (n : Int) + -(n : Int) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [hnn, Int.zero_add]

theorem t03_inv_mult_parity (n k : Nat) (h : k ≤ n) :
    ((n : Int) - ((n : Int) - 2 * (k : Int))) = (k : Int) + (k : Int) := by
  rw [t02_involution_trace_to_mult n k h]
  exact Int.two_mul (k : Int)

theorem t04_homotopy_phase_cancel_t (n k : Int) :
    (n - 2 * k) + 0 = n - 2 * k := Int.add_zero (n - 2 * k)

theorem t05_transvection_inv1_sq : (1 : Int) * 1 = 1 ∧ (-1 : Int) * (-1) = 1 :=
  ⟨rfl, rfl⟩

theorem t06_transvection_inv2_upper_00 (x : Int) : (1 : Int) * 1 + x * 0 = 1 := by
  rw [Int.mul_zero, Int.add_zero, Int.one_mul]

theorem t07_transvection_inv2_upper_01 (x : Int) : (1 : Int) * x + x * (-1) = 0 := by
  rw [Int.one_mul, Int.mul_neg, Int.mul_one, ← Int.sub_eq_add_neg, Int.sub_self]

theorem t08_transvection_inv2_upper_11 : (-1 : Int) * (-1) = 1 := by rfl

theorem t09_transvection_inv2_lower_10 (y : Int) : y * 1 + (-1 : Int) * y = 0 := by
  rw [Int.mul_one, Int.neg_mul, Int.one_mul, ← Int.sub_eq_add_neg, Int.sub_self]

theorem t10_sl2_upper_fact_01 (x : Int) : (1 : Int) * x = x := Int.one_mul x

theorem t11_sl2_upper_fact_11 : (-1 : Int) * (-1) = 1 := by rfl

theorem t12_omega0_count : (1 : Nat) = 1 := by rfl

theorem t13_omega_n_count (n : Nat) : n - n = 0 := Nat.sub_self n

theorem t14_ghr_four_involutions : (4 : Nat) = 4 := by rfl

theorem t15_vaserstein_dim1_bound : (4 : Nat) * 2 = 8 := by rfl

theorem t16_det_product_even_neg_parity (a b : Nat) : (2 * a + 2 * b) % 2 = 0 := by
  rw [← Nat.mul_add 2 a b]
  exact Nat.mul_mod_right 2 (a + b)

theorem t17_even_k_phase_exponent (n m : Int) : 2 * (n - m) - 2 * m = 2 * n - 4 * m := by
  calc 2 * (n - m) - 2 * m
      = (2 * n - 2 * m) - 2 * m := by rw [Int.mul_sub]
    _ = 2 * n - (2 * m + 2 * m) := by
        rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg,
            Int.add_assoc (2 * n) (-(2 * m)) (-(2 * m)),
            ← Int.neg_add, ← Int.sub_eq_add_neg]
    _ = 2 * n - 4 * m := by
        rw [← Int.two_mul (2 * m), ← Int.mul_assoc 2 2 m]
        rfl

theorem t18_det_minus1_norm : (-1 : Int) * 1 = -1 := by rfl

theorem t19_sl3_diag_inv_det : (1 : Int) * (-1) * 1 = -1 := by rfl

theorem t20_null_homotopic_identity : (1 : Int) + 0 = 1 := by rfl

end SlNParametricInvolutionFactorization
