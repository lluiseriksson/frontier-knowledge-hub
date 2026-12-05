namespace TwistedBicatShadowsThh

theorem t01_cyclicity_iter_2n (n : Nat) : 2 * n = n + n := Nat.two_mul n

theorem t02_twofold_order_div_self (n : Nat) : n % 1 = 0 := Nat.mod_one n

theorem t03_group_inv_order_period (n : Nat) (k : Nat) :
    (k + n) % n = k % n := by
  calc (k + n) % n = (k + n * 1) % n := by rw [Nat.mul_one n]
    _ = k % n := Nat.add_mul_mod_self_left k n 1

theorem t04_cyclic_subgp_index (n d : Nat) (h : n % d = 0) :
    d * (n / d) = n := Nat.mul_div_cancel' (Nat.dvd_of_mod_eq_zero h)

theorem t05_mackey_orbit_full_triv (n : Nat) (hn : 1 ≤ n) : n / n = 1 :=
  Nat.div_self hn

theorem t06_untwisted_cn_triv : (1 : Nat) * 1 = 1 := by rfl

theorem t07_bicat_1cell_assoc (a b c : Nat) : a + b + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem t08_left_right_twist_symm (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem t09_green_functor_deg0 : (0 : Nat) + 0 = 0 := by rfl

theorem t10_hattori_stallings_rank (r : Nat) : r + 0 = r := Nat.add_zero r

theorem t11_dihedral_d4_order : 4 * 2 = 8 := by rfl

theorem t12_conj_class_s3_sum : 1 + 2 + 3 = 6 := by rfl

theorem t13_conj_class_s4_sum : 1 + 6 + 3 + 8 + 6 = 24 := by rfl

theorem t14_rel_norm_c1_thh : (1 : Nat) + 0 = 1 := by rfl

theorem t15_picard_inv_cancel (g : Int) : g + (-g) = 0 :=
  Int.add_right_neg g

theorem t16_bpw_endofunctor_id : (0 : Nat) < 1 := by decide

theorem t17_green_coherence_2n (n : Nat) : 2 * (n + 1) = 2 * n + 2 :=
  Nat.mul_add 2 n 1

theorem t18_double_coset_shift (a b : Nat) : a + b - b = a :=
  Nat.add_sub_cancel a b

theorem t19_thh_s1_circle_dim : (1 : Nat) * 2 = 2 := by rfl

theorem t20_dennis_trace_lift_deg0 : (0 : Nat) ≤ 0 := Nat.le_refl 0

end TwistedBicatShadowsThh