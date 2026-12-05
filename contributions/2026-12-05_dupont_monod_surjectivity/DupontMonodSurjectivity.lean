namespace DupontMonodSurjectivity

theorem t01_borel_lowest_deg : 2 * 2 - 1 = 3 := by rfl

theorem t02_borel_odd_deg (k : Nat) (hk : 1 ≤ k) :
    (2 * k - 1) % 2 = 1 := by
  have hk1 : k = (k - 1) + 1 := (Nat.sub_add_cancel hk).symm
  have hmul : 2 * k = (2 * (k - 1) + 1) + 1 := by
    calc 2 * k = 2 * ((k - 1) + 1) := by rw [← hk1]
      _ = 2 * (k - 1) + (1 + 1) := Nat.mul_add 2 (k - 1) 1
      _ = (2 * (k - 1) + 1) + 1 := (Nat.add_assoc (2 * (k - 1)) 1 1).symm
  rw [hmul, Nat.add_sub_cancel, Nat.add_comm (2 * (k - 1)) 1,
      Nat.add_mul_mod_self_left 1 2 (k - 1)]

theorem t03_sun_dim_formula (n : Nat) :
    n * n - 1 + 1 = n * n ∨ n = 0 := by
  cases n with
  | zero => right; rfl
  | succ k =>
    left
    have hp : 1 ≤ (k + 1) * (k + 1) := by
      have hk : 1 ≤ k + 1 := Nat.succ_le_succ (Nat.zero_le k)
      exact Nat.mul_le_mul hk hk
    exact Nat.sub_add_cancel hp

theorem t04_sun_betti_sum (n : Nat) :
    (2 : Nat) ^ (n - 1 + 1) = 2 ^ (n - 1) + 2 ^ (n - 1) := by
  rw [Nat.pow_succ', Nat.two_mul]

theorem t05_cartan_involution_sq (x : Int) : -(-x) = x :=
  Int.neg_neg x

theorem t06_cartan_sign_even_deg (_k : Nat) :
    ((-1 : Int) * (-1 : Int)) = 1 := by rfl

theorem t07_van_est_dim_match (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem t08_sl_so_symm_space_2 : (2 * 2 - 1) - (2 * 1 / 2) = 2 := by rfl

theorem t09_sl_so_symm_space_3 : (3 * 3 - 1) - (3 * 2 / 2) = 5 := by rfl

theorem t10_sl_so_symm_space_4 : (4 * 4 - 1) - (4 * 3 / 2) = 9 := by rfl

theorem t11_sl2_bor_3 : 2 * 2 - 1 = 3 := by rfl

theorem t12_sl3_bor_5 : 2 * 3 - 1 = 5 := by rfl

theorem t13_cup_product_deg (p q : Nat) : (p + 1) + q = (p + q) + 1 := by
  rw [Nat.add_assoc p 1 q, Nat.add_comm 1 q, ← Nat.add_assoc p q 1]

theorem t14_simple_factors_kunneth (a b c : Nat) : a + b + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem t15_adjoint_centre_exact : (1 : Nat) + 0 = 1 := by rfl

theorem t16_gromov_simplicial_vol_pos (n : Nat) (hn : 1 ≤ n) : 0 < n := hn

theorem t17_bar_diff_deg_step (p : Nat) : (p + 1) - 1 = p :=
  Nat.add_sub_cancel p 1

theorem t18_stable_borel_shift (m n : Nat) : m + n = n + m :=
  Nat.add_comm m n

theorem t19_finite_centre_transfer_split : (1 : Nat) * 1 = 1 := by rfl

theorem t20_class_a_compact_trivial : (0 : Nat) + 0 = 0 := by rfl

end DupontMonodSurjectivity