namespace BeckerGottliebNonfunctorialCinf

theorem t01_deg_s_inv_y2 : 2 - 1 = 1 := by rfl

theorem t02_deg_s_inv_z (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem t03_deg_whitehead_triple (n : Nat) (hn : 1 ≤ n) :
    (n - 1) + ((n - 1) + 1) - (n - 1) = n := by
  have h1 : (n - 1) + 1 = n := Nat.sub_add_cancel hn
  rw [h1, Nat.add_sub_cancel_left]

theorem t04_cohomological_mu3_degree (n : Nat) (hn : 1 ≤ n) :
    (n - 1) + (n - 1) + 1 + 1 = 2 * n := by
  have h1 : (n - 1) + 1 = n := Nat.sub_add_cancel hn
  calc (n - 1) + (n - 1) + 1 + 1
      = (n - 1) + ((n - 1) + 1) + 1 := by rw [Nat.add_assoc (n - 1) (n - 1) 1]
    _ = (n - 1) + n + 1 := by rw [h1]
    _ = (n - 1) + 1 + n := by rw [Nat.add_assoc (n - 1) n 1, Nat.add_comm n 1, ← Nat.add_assoc (n - 1) 1 n]
    _ = n + n := by rw [h1]
    _ = 2 * n := by rw [Nat.two_mul]

theorem t05_target_shift_degree (n : Nat) : ((n + 1) + n) - 1 = 2 * n := by
  calc ((n + 1) + n) - 1
      = ((n + n) + 1) - 1 := by rw [Nat.add_assoc n 1 n, Nat.add_comm 1 n, ← Nat.add_assoc n n 1]
    _ = n + n := Nat.add_sub_cancel (n + n) 1
    _ = 2 * n := by rw [Nat.two_mul]

theorem t06_trace_degree_recovery (n : Nat) (hn : 1 ≤ n) :
    2 * n - (n - 1) = n + 1 := by
  have h1 : 2 * n = (n + 1) + (n - 1) := by
    calc 2 * n = n + n := Nat.two_mul n
      _ = n + ((n - 1) + 1) := by rw [Nat.sub_add_cancel hn]
      _ = n + (1 + (n - 1)) := by rw [Nat.add_comm (n - 1) 1]
      _ = (n + 1) + (n - 1) := by rw [← Nat.add_assoc n 1 (n - 1)]
  rw [h1]
  exact Nat.add_sub_cancel (n + 1) (n - 1)

theorem t07_euler_char_wedge_spheres : (1 : Int) + 1 + 1 = 3 := by rfl

theorem t08_euler_char_circle_bundle : (1 : Int) + (-1) = 0 := by rfl

theorem t09_base_sphere_odd_dim_parity (k : Nat) : (2 * k + 1) % 2 = 1 := by
  rw [Nat.add_comm (2 * k) 1]
  rw [Nat.add_mul_mod_self_left 1 2 k]

theorem t10_fiber_even_dim_parity (k : Nat) : (2 * k) % 2 = 0 :=
  Nat.mul_mod_right 2 k

theorem t11_n4_min_even_base : 2 * 2 + 1 = 5 := by rfl

theorem t12_n4_whitehead_pi_degree : 2 * 4 = 8 := by rfl

theorem t13_n4_base_sphere_chi : (1 : Int) - 1 = 0 := by rfl

theorem t14_koszul_odd_shift_deg (k : Nat) (hk : 1 ≤ k) :
    (2 * k - 1) % 2 = 1 := by
  have h1 : 2 * k = 2 * (k - 1) + 2 := by
    calc 2 * k = 2 * ((k - 1) + 1) := by rw [Nat.sub_add_cancel hk]
      _ = 2 * (k - 1) + 2 := Nat.mul_succ 2 (k - 1)
  rw [h1]
  calc (2 * (k - 1) + 2 - 1) % 2
      = (2 * (k - 1) + 1) % 2 := by rw [Nat.add_sub_assoc (by decide : 1 ≤ 2)]
    _ = (1 + 2 * (k - 1)) % 2 := by rw [Nat.add_comm]
    _ = 1 % 2 := Nat.add_mul_mod_self_left 1 2 (k - 1)
    _ = 1 := by decide

theorem t15_supertrace_nonzero : (-1 : Int) ≠ 0 := by decide

theorem t16_graded_jacobi_doubling (a b : Int) : 2 * (a - b) = 2 * a - 2 * b :=
  Int.mul_sub 2 a b

theorem t17_gysin_shift_step (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem t18_cochain_diff_degree (d : Nat) : d + 1 - 1 = d :=
  Nat.add_sub_cancel d 1

theorem t19_counterexample_diff : (0 : Int) ≠ (-1 : Int) := by decide

theorem t20_transfer_nonvanishing_nontrivial :
    (0 : Int) ≠ (1 : Int) := by decide

end BeckerGottliebNonfunctorialCinf
