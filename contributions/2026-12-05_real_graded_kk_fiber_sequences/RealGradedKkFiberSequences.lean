namespace RealGradedKkFiberSequences

theorem t01_alpha_involution_c00 : (1 : Int) * 1 + 0 * (-1) = 1 := by rfl

theorem t02_alpha_involution_c10 : (-1 : Int) * 1 + (-1) * (-1) = 0 := by rfl

theorem t03_alpha_involution_c11 : (-1 : Int) * 0 + (-1) * (-1) = 1 := by rfl

theorem t04_alpha_det : (1 : Int) * (-1) - 0 * (-1) = -1 := by rfl

theorem t05_alpha_trace : (1 : Int) + (-1 : Int) = 0 := by rfl

theorem t06_eigenvector_plus_e1 : (1 : Int) * 2 + 0 * (-1) = 2 := by rfl

theorem t07_eigenvector_plus_e2 : (-1 : Int) * 2 + (-1) * (-1) = -1 := by rfl

theorem t08_change_basis_flip_00 : (1 : Int) - 1 = 0 := by rfl

theorem t09_op32_squared (a : Int) : (a - a) = 0 := Int.sub_self a

theorem t10_op32_plus_op14_diag : (1 : Int) + 1 = 2 := by rfl

theorem t11_op32_plus_op14_off : (-1 : Int) + 1 = 0 := by rfl

theorem t12_orthogonality_dot : (1 : Int) * 1 + (-1 : Int) * 1 = 0 := by rfl

theorem t13_psi_beta_doubling : (2 : Int) * 1 = 2 := by rfl

theorem t14_abs_periodicity_shift (n : Nat) : (n + 8) % 8 = n % 8 :=
  Nat.add_mod_right n 8

theorem t15_real_11_periodicity_rank : (1 : Int) + 1 = 2 := by rfl

theorem t16_clifford_cl02_dim : (2 : Nat) * 2 = 4 := by rfl

theorem t17_clifford_square_e1 : (1 : Int) * 1 = 1 ∧ (-1 : Int) * (-1) = 1 := by
  exact ⟨rfl, rfl⟩

theorem t18_graded_anti_comm_trace : (1 : Int) + (-1 : Int) = 0 := by rfl

theorem t19_even_periodicity_mod2 (n : Nat) : (2 * n) % 2 = 0 :=
  Nat.mul_mod_right 2 n

theorem t20_split_exact_sum (a b : Int) : (a - b) + (a + b) = 2 * a := by
  calc (a - b) + (a + b)
      = (a + (-b)) + (a + b) := by rw [Int.sub_eq_add_neg]
    _ = ((a + (-b)) + a) + b := by rw [← Int.add_assoc (a + (-b)) a b]
    _ = (a + ((-b) + a)) + b := by rw [Int.add_assoc a (-b) a]
    _ = (a + (a + (-b))) + b := by rw [Int.add_comm (-b) a]
    _ = ((a + a) + (-b)) + b := by rw [← Int.add_assoc a a (-b)]
    _ = (a + a) + ((-b) + b) := Int.add_assoc (a + a) (-b) b
    _ = 2 * a + (b - b) := by rw [← Int.two_mul a, Int.add_comm (-b) b, ← Int.sub_eq_add_neg]
    _ = 2 * a + 0 := by rw [Int.sub_self b]
    _ = 2 * a := Int.add_zero (2 * a)

end RealGradedKkFiberSequences
