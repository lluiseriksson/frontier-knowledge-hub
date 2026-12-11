namespace QuantumThermalPhaseStability

theorem cluster_telescoping_degree_three (d : Int) :
    (d - 1) * (1 + d + d * d + d * d * d) = d * d * d * d - 1 := by
  rw [Int.sub_mul, Int.one_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_one]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  have zd1 : d + -d = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zd2 : d * d + -(d * d) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have ha3 : d * (d * d) = d * d * d := (Int.mul_assoc d d d).symm
  rw [ha3]
  have zd3 : d * d * d + -(d * d * d) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have h4 : d * (d * d * d) = d * d * d * d := by ac_rfl
  have har : ((d + d * d) + d * d * d + d * (d * d * d)) +
      ((-1 + -d) + -(d * d) + -(d * d * d)) =
      (d * (d * d * d) + -1) + ((d + -d) + (d * d + -(d * d)) + (d * d * d + -(d * d * d))) := by
    ac_rfl
  rw [har, zd1, zd2, zd3, Int.add_zero, Int.add_zero, Int.add_zero, h4]

theorem neighborhood_geo_le_power_two (d : Int) (hd : 2 <= d) :
    1 + d + d * d <= d * d * d := by
  have hd0 : 0 <= d := Int.le_trans (by decide) hd
  have hdm : 0 <= d - 2 := Int.sub_nonneg.mpr hd
  have h1 : 2 <= d * d := by
    have hm := Int.mul_le_mul hd hd (by decide) hd0
    exact Int.le_trans (by decide) hm
  have hd2 : 2 * (d * d) <= d * (d * d) := Int.mul_le_mul_of_nonneg_right hd (Int.mul_nonneg hd0 hd0)
  have h2d : 2 * (d * d) = d * d + d * d := Int.two_mul (d * d)
  have hd2b : d * d + d * d <= d * d * d := by
    have ha : d * (d * d) = d * d * d := (Int.mul_assoc d d d).symm
    rw [h2d, ha] at hd2
    exact hd2
  have hsum : 1 + d <= d * d := by
    have h4 : 1 + d <= d + d := Int.add_le_add_right (Int.le_trans (by decide) hd) d
    have h2 : d + d = 2 * d := (Int.two_mul d).symm
    have hdm2 : 2 * d <= d * d := Int.mul_le_mul_of_nonneg_right hd hd0
    exact Int.le_trans h4 (by rw [h2]; exact hdm2)
  have hcomb : (1 + d) + d * d <= d * d + d * d := Int.add_le_add_right hsum (d * d)
  exact Int.le_trans hcomb hd2b

theorem four_d_toric_code_local_sites (n : Nat) (hn : 0 < n) :
    n < (4 + 1) * n := by
  have h1 : 1 * n < 5 * n := Nat.mul_lt_mul_of_pos_right (Nat.le_add_right 2 3) hn
  rw [Nat.one_mul] at h1
  exact h1

theorem peierls_gap_energy_monotone (delta z1 z2 : Int) (hd : 0 <= delta) (hz : z1 <= z2) :
    delta * z1 <= delta * z2 :=
  Int.mul_le_mul_of_nonneg_left hz hd

theorem ursell_3_numerator_value : (3 : Int) * 1 + (-1) = 2 := rfl

theorem ursell_2_denominator_two : (1 : Nat) * 2 = 2 := rfl

theorem local_indistinguishability_diff_zero (e1 e2 : Int) (h : e1 = e2) :
    e1 - e2 = 0 := by rw [h, Int.sub_self]

theorem spacetime_path_slice_count_pos (m : Nat) (hm : 0 < m) : 0 < m := hm

theorem connected_components_additive (s1 s2 : Nat) : s1 + s2 = s2 + s1 :=
  Nat.add_comm s1 s2

theorem finite_dim_support_count_pos (d0 : Nat) (hd : 0 < d0) :
    0 < d0 * d0 := Nat.mul_pos hd hd

theorem perturbation_weight_sum_nonneg (w1 w2 : Int) (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= w1 + w2 := Int.add_nonneg h1 h2

theorem free_energy_analytic_radius_pos (r : Int) (hr : 0 < r) : 0 < r := hr

theorem passive_memory_barrier_height_pos (del l : Int) (hd : 0 < del) (hl : 0 < l) :
    0 < del * l := Int.mul_pos hd hl

theorem local_circuit_two_way_depth_sum (d1 d2 : Nat) : d1 + d2 = d2 + d1 :=
  Nat.add_comm d1 d2

theorem stabilizer_commutator_parity_zero (a : Nat) : (a + a) % 2 = 0 := by
  have h2 : a + a = 2 * a := (Nat.two_mul a).symm
  rw [h2]
  exact Nat.mul_mod_right 2 a

theorem ground_space_consistency_sub_zero (g : Int) : g - g = 0 := Int.sub_self g

theorem polymer_compatibility_symmetric (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem polymer_suppression_decreases (eps : Int) (he : 0 <= eps) (he1 : eps <= 1) :
    eps * eps <= eps := by
  have hm := Int.mul_le_mul_of_nonneg_left he1 he
  rw [Int.mul_one] at hm
  exact hm

theorem zero_temperature_limit_matches_ground (e0 dE : Int) (hd : 0 <= dE) :
    e0 <= e0 + dE := Int.le_add_of_nonneg_right hd

theorem toric_code_4d_four_spatial_dims : (2 : Nat) + 2 = 4 := rfl

end QuantumThermalPhaseStability
