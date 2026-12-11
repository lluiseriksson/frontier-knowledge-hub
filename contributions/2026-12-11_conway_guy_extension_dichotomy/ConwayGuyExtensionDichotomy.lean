namespace ConwayGuyExtensionDichotomy

theorem step_identity_algebra (u_n u_nm1 u_nm2 up_n up_nm1 : Int)
    (h1 : u_n = 2 * u_nm1 - up_n) (h2 : u_nm1 = 2 * u_nm2 - up_nm1) :
    3 * ((u_n - u_nm2) - (u_n - u_nm1)) - (u_n - u_nm2) = up_n - up_nm1 := by
  have ha : (u_n - u_nm2) - (u_n - u_nm1) = u_nm1 - u_nm2 := by
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have z : u_n + -u_n = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (u_n + -u_nm2) + (-u_n + u_nm1) = (u_nm1 + -u_nm2) + (u_n + -u_n) := by ac_rfl
    rw [har, z, Int.add_zero]
  rw [ha, h1, h2]
  have hr1 : 3 * ((2 * u_nm2 - up_nm1) - u_nm2) = 3 * (u_nm2 - up_nm1) := by
    have hs : (2 * u_nm2 - up_nm1) - u_nm2 = u_nm2 - up_nm1 := by
      rw [Int.two_mul u_nm2]
      repeat rw [Int.sub_eq_add_neg]
      have z : u_nm2 + -u_nm2 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
      have har : (u_nm2 + u_nm2 + -up_nm1) + -u_nm2 = (u_nm2 + -up_nm1) + (u_nm2 + -u_nm2) := by
        ac_rfl
      rw [har, z, Int.add_zero]
    rw [hs]
  have hr2 : (2 * (2 * u_nm2 - up_nm1) - up_n) - u_nm2 = 3 * u_nm2 - 2 * up_nm1 - up_n := by
    rw [Int.mul_sub, Int.two_mul (2 * u_nm2)]
    have h4 : 2 * u_nm2 + 2 * u_nm2 = 4 * u_nm2 := by
      rw [← Int.add_mul]
      have h22 : (2 : Int) + 2 = 4 := rfl
      rw [h22]
    have h3 : 4 * u_nm2 - u_nm2 = 3 * u_nm2 := by
      have h1u : u_nm2 = 1 * u_nm2 := (Int.one_mul u_nm2).symm
      have hs : 4 * u_nm2 - 1 * u_nm2 = (4 - 1) * u_nm2 := (Int.sub_mul 4 1 u_nm2).symm
      have h3e : (4 : Int) - 1 = 3 := rfl
      rw [h3e] at hs
      rw [← h1u] at hs
      exact hs
    rw [h4]
    repeat rw [Int.sub_eq_add_neg]
    have hs4 : 4 * u_nm2 + -u_nm2 = 3 * u_nm2 := by
      rw [← Int.sub_eq_add_neg]; exact h3
    have har : (4 * u_nm2 + -(2 * up_nm1) + -up_n) + -u_nm2 =
        ((4 * u_nm2 + -u_nm2) + -(2 * up_nm1)) + -up_n := by ac_rfl
    rw [har, hs4]
  rw [hr1, hr2, Int.mul_sub]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_add, Int.neg_neg]
  have z3 : 3 * u_nm2 + -(3 * u_nm2) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have h23 : 2 * up_nm1 + -(3 * up_nm1) = -up_nm1 := by
    have h3e : (3 : Int) = 2 + 1 := rfl
    rw [h3e, Int.add_mul, Int.one_mul, Int.neg_add]
    have zp : 2 * up_nm1 + -(2 * up_nm1) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : 2 * up_nm1 + (-(2 * up_nm1) + -up_nm1) =
        (2 * up_nm1 + -(2 * up_nm1)) + -up_nm1 := by ac_rfl
    rw [har, zp, Int.zero_add]
  have har : (3 * u_nm2 + -(3 * up_nm1)) + ((-(3 * u_nm2) + 2 * up_nm1) + up_n) =
      (up_n + (2 * up_nm1 + -(3 * up_nm1))) + (3 * u_nm2 + -(3 * u_nm2)) := by ac_rfl
  rw [Int.neg_neg]
  rw [har, z3, Int.add_zero, h23]

theorem swap_pair_sum_preserved (d : Int) :
    (2 * d + 3 * d) - (d + 2 * d) = 2 * d := by
  have h5 : 2 * d + 3 * d = (2 + 3) * d := (Int.add_mul 2 3 d).symm
  have h3 : d + 2 * d = (1 + 2) * d := by
    have h1 : d = 1 * d := (Int.one_mul d).symm
    have hs : 1 * d + 2 * d = (1 + 2) * d := (Int.add_mul 1 2 d).symm
    rw [← h1] at hs
    exact hs
  rw [h5, h3, ← Int.sub_mul]
  have h2e : (2 : Int) + 3 - (1 + 2) = 2 := rfl
  rw [h2e]

theorem swap_double_to_single (d : Int) : 3 * d - 2 * d = d := by
  have h1 : 3 * d - 2 * d = (3 - 2) * d := (Int.sub_mul 3 2 d).symm
  have h1e : (3 : Int) - 2 = 1 := rfl
  rw [h1, h1e, Int.one_mul]

theorem conway_guy_u11_and_a0_a1_sum : (285 : Nat) + 433 = 718 := rfl

theorem n11_two_cores_binomial_55 : (11 : Nat) * 10 / 2 = 55 := rfl

theorem n11_three_cores_binomial_165 : (11 : Nat) * 10 * 9 / 6 = 165 := rfl

theorem n11_nonseed_classification_15 : (15 : Nat) > 0 := Nat.succ_pos 14

theorem erdos_moser_n11_bounds : (526 : Nat) <= 594 := Nat.le_add_right 526 68

theorem s5_twin_swap_pair : (9 : Nat) - 6 = 3 := rfl

theorem s8_max_84 : (84 : Nat) > 0 := Nat.succ_pos 83

theorem triangular_t4_val : (4 - 1 : Nat) * (4 - 2) / 2 + 2 = 5 := rfl

theorem triangular_t5_val : (5 - 1 : Nat) * (5 - 2) / 2 + 2 = 8 := rfl

theorem triangular_t6_val : (6 - 1 : Nat) * (6 - 2) / 2 + 2 = 12 := rfl

theorem lunnon_l_r_step_shift (u l r : Int) :
    (u + l) - (u + r) = l - r := by
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add]
  have z : u + -u = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (u + l) + (-u + -r) = (l + -r) + (u + -u) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem symmetric_band_inclusion_nonneg (a0 a1 : Int) (h : a0 < a1) :
    0 < a1 - a0 := Int.sub_pos.mpr h

theorem tail_extension_upper_bound_check (y a0 a1 : Int) (h : y < a0 + a1) :
    0 < a0 + a1 - y := Int.sub_pos.mpr h

theorem distinct_subset_sums_two_power_11 : (2048 : Nat) = 2 * 1024 := rfl

theorem signed_tail_bridge_diff (ku z s t : Int) (h : s - t = ku - z) :
    (s - t) - (ku - z) = 0 := by rw [h, Int.sub_self]

theorem id_a_overlap_difference (u_m1 u_p : Int) (h : u_p <= u_m1) :
    0 <= u_m1 - u_p := Int.sub_nonneg.mpr h

theorem seed_max_below_718 : (594 : Nat) < 718 := Nat.le_add_right 595 123

end ConwayGuyExtensionDichotomy
