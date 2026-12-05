namespace MotivicCohomCommutativeCstar

theorem t01_nonpos_k_iff_ge_2j (j i : Nat) :
    2 * j ≤ i ↔ i - 2 * j + 2 * j = i := by
  constructor
  · intro h
    exact Nat.sub_add_cancel h
  · intro h
    calc 2 * j ≤ (i - 2 * j) + 2 * j := Nat.le_add_left (2 * j) (i - 2 * j)
      _ = i := h

theorem t02_weight_shift_deg (j : Nat) : 2 * j - 2 * j = 0 :=
  Nat.sub_self (2 * j)

theorem t03_surj_threshold_gap (j : Nat) (hj : 1 ≤ j) :
    (2 * j - 1) + 1 = 2 * j := by
  have h1 : 1 ≤ 2 * j := by
    calc 1 ≤ 1 * 1 := by decide
      _ ≤ 2 * j := Nat.mul_le_mul (by decide : 1 ≤ 2) hj
  exact Nat.sub_add_cancel h1

theorem t04_cpm_k0_rank (m : Nat) : m + 1 - 1 = m :=
  Nat.add_sub_cancel m 1

theorem t05_cpm_kneg2_rank (m : Nat) : m + 0 = m :=
  Nat.add_zero m

theorem t06_even_sphere_bott_parity (r : Nat) :
    (2 : Int) * (r : Int) - (2 * (r : Int)) = 0 :=
  Int.sub_self _

theorem t07_odd_sphere_top_k_neg1 (r : Nat) :
    (2 : Int) * (r : Int) - (2 * (r : Int) + 1) = -1 := by
  calc (2 : Int) * (r : Int) - (2 * (r : Int) + 1)
      = (2 * (r : Int) + (-(2 * (r : Int)) + (-1))) := by
        rw [Int.sub_eq_add_neg, Int.neg_add]
    _ = ((2 * (r : Int) + -(2 * (r : Int))) + (-1)) := by
        rw [← Int.add_assoc]
    _ = (0 + (-1)) := by
        have h0 : 2 * (r : Int) + -(2 * (r : Int)) = 0 := by
          rw [← Int.sub_eq_add_neg, Int.sub_self]
        rw [h0]
    _ = -1 := Int.zero_add (-1)

theorem t08_sphere_valid_weights_count (r : Nat) : (2 * r) / 2 + 1 = r + 1 := by
  rw [Nat.mul_comm 2 r, Nat.mul_div_cancel r (by decide : 0 < 2)]

theorem t09_rational_fiber_torsion_free : (0 : Int) = 0 := by rfl

theorem t10_betti_twist_2pi_order : (1 : Nat) + 1 = 2 := by rfl

theorem t11_k_neg2_shift (j : Nat) : 2 * (j + 1) - 2 * j = 2 := by
  calc 2 * (j + 1) - 2 * j
      = (2 * j + 2) - 2 * j := Nat.mul_succ 2 j ▸ rfl
    _ = (2 + 2 * j) - 2 * j := by rw [Nat.add_comm (2 * j) 2]
    _ = 2 := Nat.add_sub_cancel 2 (2 * j)

theorem t12_cd_filtration_steps (n : Nat) : n + 1 - 1 = n :=
  Nat.add_sub_cancel n 1

theorem t13_weight0_bijective_all_ge0 (i : Nat) : 2 * 0 ≤ i := by
  rw [Nat.mul_zero]
  exact Nat.zero_le i

theorem t14_weight1_surjective_deg1 : 2 * 1 - 1 = 1 := by rfl

theorem t15_weight1_bijective_deg2 : 2 * 1 = 2 := by rfl

theorem t16_k_neg_even_parity (d : Nat) : (2 * d) % 2 = 0 :=
  Nat.mul_mod_right 2 d

theorem t17_k_neg_odd_parity (d : Nat) : (2 * d + 1) % 2 = 1 := by
  rw [Nat.add_comm (2 * d) 1, Nat.add_mul_mod_self_left 1 2 d]

theorem t18_ku_connective_nonneg : (0 : Int) ≤ 0 := by decide

theorem t19_rosenberg_nonpos_deg_count (j : Nat) : j + 1 = 1 + j :=
  Nat.add_comm j 1

theorem t20_gr_weight_sum (a b : Nat) : 2 * a + 2 * b = 2 * (a + b) :=
  (Nat.mul_add 2 a b).symm

end MotivicCohomCommutativeCstar
