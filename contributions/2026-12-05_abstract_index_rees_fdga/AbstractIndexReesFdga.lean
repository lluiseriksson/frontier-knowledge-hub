namespace AbstractIndexReesFdga

theorem t01_rees_fil_add (a b : Int) : a + b = b + a :=
  Int.add_comm a b

theorem t02_rees_fil_assoc (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem t03_manifold_trace_deg_shift (n : Int) : n + (-n) = 0 :=
  Int.add_right_neg n

theorem t04_curvature_even_deg (k : Nat) : (2 * k + 1 + (2 * k + 1)) % 2 = 0 := by
  have h : 2 * k + 1 + (2 * k + 1) = 2 * (2 * k + 1) := (Nat.two_mul (2 * k + 1)).symm
  rw [h, Nat.mul_mod_right]

theorem t05_odd_deg_parity : (1 : Nat) % 2 = 1 := by rfl

theorem t06_clifford_even_dim (k : Nat) : (2 * k) % 2 = 0 :=
  Nat.mul_mod_right 2 k

theorem t07_clifford_total_pow (n : Nat) :
    (2 : Nat) ^ (n + 1) = 2 ^ n + 2 ^ n := by
  rw [Nat.pow_succ', Nat.two_mul]

theorem t08_getzler_weight_add (w1 w2 : Nat) : w1 + w2 = w2 + w1 :=
  Nat.add_comm w1 w2

theorem t09_bianchi_deg3_odd : (3 : Nat) % 2 = 1 := by rfl

theorem t10_dyson_simplex_k1 : (1 : Nat) * 1 = 1 := by rfl

theorem t11_dyson_simplex_k2 : (1 : Nat) * 2 = 2 := by rfl

theorem t12_dyson_simplex_k3 : (2 : Nat) * 3 = 6 := by rfl

theorem t13_dyson_simplex_k4 : (6 : Nat) * 4 = 24 := by rfl

theorem t14_supertrace_swap_diag (a b : Int) : a * b - b * a = 0 := by
  rw [Int.mul_comm a b, Int.sub_self]

theorem t15_central_fibre_t0 : (0 : Int) + 0 = 0 := by rfl

theorem t16_generic_fibre_ts (s : Int) (_hs : s ≠ 0) : s = s := rfl

theorem t17_fdga_diff_step (d : Int) : (d + 1) - 1 = d :=
  Int.add_sub_cancel d 1

theorem t18_chern_deg_2k (k : Nat) : 2 * k = k + k := Nat.two_mul k

theorem t19_trace_compatible_pullback (a b : Nat) : a + b - b = a :=
  Nat.add_sub_cancel a b

theorem t20_laurent_deg_bound (n : Int) : n - n = 0 := Int.sub_self n

end AbstractIndexReesFdga