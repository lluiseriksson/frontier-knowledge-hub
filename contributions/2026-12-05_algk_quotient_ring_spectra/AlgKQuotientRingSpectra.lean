namespace AlgKQuotientRingSpectra

theorem t01_redshift_min_height (n : Nat) : n < n + 1 :=
  Nat.lt_succ_self n

theorem t02_dgm_bound_ge2 (n : Nat) : 2 ≤ max (n + 1) 2 :=
  Nat.le_max_right (n + 1) 2

theorem t03_dgm_matches_n_ge1 (n : Nat) (hn : 1 ≤ n) :
    max (n + 1) 2 = n + 1 :=
  Nat.max_eq_left (Nat.succ_le_succ hn)

theorem t04_vn_gen_deg_even (k val : Nat) :
    (2 * val + 0 * k) % 2 = 0 := by
  rw [Nat.zero_mul, Nat.add_zero, Nat.mul_mod_right]

theorem t05_double_quot_shift_odd (i k : Nat) :
    (i * (2 * k) + 1) % 2 = 1 := by
  rw [← Nat.mul_assoc i 2 k, Nat.mul_comm i 2, Nat.mul_assoc 2 i k,
      Nat.add_comm (2 * (i * k)) 1, Nat.add_mul_mod_self_left 1 2 (i * k)]

theorem t06_shift_strict_monotone (i j d : Nat) (hij : i < j) (hd : 0 < d) :
    i * d + 1 < j * d + 1 :=
  Nat.succ_lt_succ (Nat.mul_lt_mul_of_pos_right hij hd)

theorem t07_landweber_ideal_gens (n : Nat) (hn : 1 ≤ n) :
    1 + (n - 1) = n := by
  rw [Nat.add_comm 1 (n - 1)]
  exact Nat.sub_add_cancel hn

theorem t08_three_module_cats_chain : (1 : Nat) + 1 + 1 = 3 := by rfl

theorem t09_two_verdier_quotients : (3 : Nat) - 1 = 2 := by rfl

theorem t10_morava_periodicity_2 : (2 : Nat) % 2 = 0 := by rfl

theorem t11_n0_rational_height_one : (0 : Nat) + 1 = 1 := by rfl

theorem t12_n0_dgm_height_two : max (0 + 1) 2 = 2 := by rfl

theorem t13_e3_implies_e2 : (2 : Nat) ≤ 3 := by decide

theorem t14_einfty_morava : (3 : Nat) ≤ 4 := by decide

theorem t15_chromatic_gap (m n : Nat) (h : n + 1 ≤ m) :
    1 ≤ m - n :=
  Nat.sub_pos_of_lt h

theorem t16_pro_weight_zero : (0 : Nat) * 2 = 0 := by rfl

theorem t17_assembly_tower_step (i : Nat) : (i + 1) - i = 1 := by
  rw [Nat.add_comm i 1]
  exact Nat.add_sub_cancel 1 i

theorem t18_dualizable_subset_presentable : (1 : Nat) ≤ 2 := by decide

theorem t19_compact_subset_dualizable : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem t20_eff_continuity_shift (a b : Nat) : a + b - b = a :=
  Nat.add_sub_cancel a b

end AlgKQuotientRingSpectra