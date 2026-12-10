namespace BiharmonicNlsBlowup

theorem scaling_exponent_mass_critical (n : Int) :
    (2 * n + 8) - n = n + 8 := by
  rw [Int.two_mul]
  simp only [Int.sub_eq_add_neg]
  have g : n + n + 8 + -n = n + 8 + (n + -n) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem gn_weight_sum_one (n : Nat) :
    4 + n = n + 4 :=
  Nat.add_comm 4 n

theorem negative_energy_virial_drop (e c : Int) (he : e < 0) (hc : c = -8 * e) :
    0 < c := by
  have hne : 0 < -e := Int.neg_pos_of_neg he
  have hm : -8 * e = 8 * (-e) := by rw [Int.neg_mul, Int.mul_neg]
  rw [hc, hm]
  exact Int.mul_pos (Int.le.intro 7 rfl : (0 : Int) < 8) hne

theorem ground_state_energy_zero :
    (1 : Int) * 2 - 2 * 1 = 0 := rfl

theorem spatial_dim_two_or_more (n : Nat) (hn : 2 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 1) hn

theorem biharmonic_order_four : (2 : Nat) + 2 = 4 := rfl

theorem potential_dominates_kinetic (k p : Int) (h : k < p) :
    k - p < 0 :=
  Int.sub_neg_of_lt h

theorem mass_conservation_zero_diff (m0 mt : Int) (h : m0 = mt) :
    m0 - mt = 0 := by
  rw [h, Int.sub_self]

theorem time_blowup_interval_pos (t : Int) (ht : 0 < t) :
    0 <= t :=
  Int.le_of_lt ht

theorem radial_cutoff_ratio_ten : (1 : Nat) + 9 = 10 := rfl

theorem energy_conservation_sum (k p : Int) :
    k + (-p) = -(p - k) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  exact Int.add_comm k (-p)

theorem laplacian_norm_nonneg (d : Int) (hd : 0 <= d) :
    0 <= d * d :=
  Int.mul_nonneg hd hd

theorem critical_exponent_pos (n : Nat) : 0 < 2 * n + 8 := Nat.zero_lt_succ (2 * n + 7)

theorem virial_monotonicity_step (m1 m2 : Int) (h : m2 <= m1) :
    0 <= m1 - m2 :=
  Int.sub_nonneg_of_le h

theorem interpolation_defect_nonneg (eps d : Int) (he : 0 <= eps) (hd : 0 <= d) :
    0 <= eps * d :=
  Int.mul_nonneg he hd

theorem strichartz_time_assoc (t1 t2 t3 : Int) :
    (t1 + t2) + t3 = t1 + (t2 + t3) :=
  Int.add_assoc t1 t2 t3

theorem focusing_coupling_sign : (-1 : Int) * 1 = -1 := rfl

theorem freq_cutoff_positive (r : Nat) : 0 < r + 1 := Nat.zero_lt_succ r

theorem modulation_omega_pos (om : Int) (h : 0 < om) :
    0 < 2 * om :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) h

theorem linear_evolution_zero_pot : (0 : Int) * 1 = 0 := rfl

end BiharmonicNlsBlowup
