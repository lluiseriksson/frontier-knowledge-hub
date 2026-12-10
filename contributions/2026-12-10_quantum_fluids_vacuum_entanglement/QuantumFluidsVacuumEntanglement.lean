namespace QuantumFluidsVacuumEntanglement

theorem normal_mode_potential_diagonalization (p1 p2 : Int) :
    2 * (p1 * p1 + p2 * p2 + (p2 - p1) * (p2 - p1)) =
    (p1 + p2) * (p1 + p2) + 3 * ((p1 - p2) * (p1 - p2)) := by
  have hp : (p1 + p2) * (p1 + p2) = p1 * p1 + 2 * (p1 * p2) + p2 * p2 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hc : p2 * p1 = p1 * p2 := Int.mul_comm p2 p1
    have h2 : p1 * p2 + p1 * p2 = 2 * (p1 * p2) := (Int.two_mul (p1 * p2)).symm
    have ha : (p1 * p1 + p1 * p2) + (p2 * p1 + p2 * p2) = p1 * p1 + (p1 * p2 + p1 * p2) + p2 * p2 := by
      rw [hc]
      ac_rfl
    rw [ha, h2]
  have hm : (p1 - p2) * (p1 - p2) = p1 * p1 - 2 * (p1 * p2) + p2 * p2 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have hc : p2 * p1 = p1 * p2 := Int.mul_comm p2 p1
    have hs : -(p1 * p2) + -(p2 * p1) = -(2 * (p1 * p2)) := by
      rw [hc, ← Int.neg_add, ← Int.two_mul]
    have ha : (p1 * p1 + -(p1 * p2)) + (-(p2 * p1) + p2 * p2) =
        p1 * p1 + (-(p1 * p2) + -(p2 * p1)) + p2 * p2 := by ac_rfl
    rw [ha, hs]
  have hsym : (p2 - p1) * (p2 - p1) = (p1 - p2) * (p1 - p2) := by
    have hn : p2 - p1 = -(p1 - p2) := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
    rw [hn, Int.neg_mul_neg]
  rw [hsym]
  have hl : 2 * (p1 * p1 + p2 * p2 + (p1 - p2) * (p1 - p2)) =
      2 * (p1 * p1 + p2 * p2) + 2 * ((p1 - p2) * (p1 - p2)) := Int.mul_add _ _ _
  have hr : (p1 + p2) * (p1 + p2) + 3 * ((p1 - p2) * (p1 - p2)) =
      (p1 + p2) * (p1 + p2) + ((p1 - p2) * (p1 - p2) + 2 * ((p1 - p2) * (p1 - p2))) := by
    have h3 : 3 * ((p1 - p2) * (p1 - p2)) =
        (p1 - p2) * (p1 - p2) + 2 * ((p1 - p2) * (p1 - p2)) := by
      have p3 : (3 : Int) = 1 + 2 := rfl
      rw [p3, Int.add_mul, Int.one_mul]
    rw [h3]
  rw [hl, hr]
  have h2sq : 2 * (p1 * p1 + p2 * p2) = (p1 + p2) * (p1 + p2) + (p1 - p2) * (p1 - p2) := by
    rw [hp, hm, Int.sub_eq_add_neg]
    have z : 2 * (p1 * p2) + -(2 * (p1 * p2)) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have ha :
        (p1 * p1 + 2 * (p1 * p2) + p2 * p2) + (p1 * p1 + -(2 * (p1 * p2)) + p2 * p2) =
        (p1 * p1 + p1 * p1) + (p2 * p2 + p2 * p2) + (2 * (p1 * p2) + -(2 * (p1 * p2))) := by ac_rfl
    rw [ha, z, Int.add_zero, ← Int.two_mul (p1 * p1), ← Int.two_mul (p2 * p2), ← Int.mul_add]
  rw [h2sq, Int.add_assoc]

theorem ppt_entanglement_squeezing_violation : (1 : Nat) * 1 * 4 < 16 := Nat.le_add_right 5 11

theorem heisenberg_vacuum_physical : (25 : Nat) > 16 := Nat.le_add_right 17 8

theorem frequency_ratio_squared_three : (3 : Nat) > 1 := Nat.le_add_right 2 1

theorem bec_1d_detection_below_entanglement : (48 : Nat) < 54 := Nat.le_add_right 49 5

theorem bec_2d_detection_below_entanglement : (56 : Nat) < 68 := Nat.le_add_right 57 11

theorem polariton_relative_error_bound : (12 : Nat) < 13 := Nat.le_refl 13

theorem lattice_kinetic_potential_nonneg (pi dp mphi : Int) :
    0 <= pi * pi + dp * dp + mphi * mphi := by
  have sq : forall x : Int, 0 <= x * x := by
    intro x
    match Int.le_total 0 x with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg (Int.add_nonneg (sq pi) (sq dp)) (sq mphi)

theorem covariance_determinant_positive (a b c : Int) (h : c * c < a * b) :
    0 < a * b - c * c :=
  Int.sub_pos_of_lt h

theorem three_sigma_detection_threshold (err sig : Int) (he : 0 < err) (h : 3 * err <= sig) :
    err <= sig := by
  have p3 : (3 : Int) = 1 + 2 := rfl
  rw [p3, Int.add_mul, Int.one_mul] at h
  have h1 : err <= err + 2 * err := Int.le_add_of_nonneg_right (Int.mul_nonneg (Int.le.intro 2 rfl) (Int.le_of_lt he))
  exact Int.le_trans h1 h

theorem disjoint_regions_separation (r1 r2 : Nat) (h : r1 < r2) :
    0 < r2 - r1 :=
  Nat.sub_pos_of_lt h

theorem gaussian_mode_count_pos (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem symplectic_trace_comm (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem acoustic_speed_pos (h cs : Int) (hh : 0 < h) (hc : 0 < cs) :
    0 < h * cs :=
  Int.mul_pos hh hc

theorem thermal_noise_shift (n dn : Int) :
    (n + dn) - dn = n :=
  Int.add_sub_cancel n dn

theorem vacuum_ground_state_diff (e : Int) :
    e - e = 0 :=
  Int.sub_self e

theorem local_mode_weight_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem phase_space_dim_even (n : Nat) :
    2 * n = n + n :=
  Nat.two_mul n

theorem mode_radius_halved (r1 r2 : Nat) (h : r1 <= r2) :
    r1 <= r2 + 1 :=
  Nat.le_trans h (Nat.le_succ r2)

theorem boson_quadrature_scale_one (q : Int) :
    q * 1 = q :=
  Int.mul_one q

end QuantumFluidsVacuumEntanglement
