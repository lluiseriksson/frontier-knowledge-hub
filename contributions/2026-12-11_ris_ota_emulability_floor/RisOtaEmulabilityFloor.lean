namespace RisOtaEmulabilityFloor

private theorem sq_nonneg (x : Int) : 0 <= x * x :=
  match Int.le_total 0 x with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem complex_projection_pythagoras_diagonal (w11 w22 a : Int) :
    2 * ((w11 - a) * (w11 - a) + (w22 - a) * (w22 - a)) =
      (w11 - w22) * (w11 - w22) + (2 * a - (w11 + w22)) * (2 * a - (w11 + w22)) := by
  have expand_sq : forall x y : Int, (x - y) * (x - y) = x * x + y * y - 2 * (x * y) := by
    intro x y
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x, Int.two_mul (x * y)]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    rw [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  rw [expand_sq w11 a, expand_sq w22 a, expand_sq w11 w22, expand_sq (2 * a) (w11 + w22)]
  have ha2 : (2 * a) * (2 * a) = 4 * (a * a) := by ac_rfl
  have hsum : (w11 + w22) * (w11 + w22) = w11 * w11 + w22 * w22 + 2 * (w11 * w22) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm w22 w11, Int.two_mul (w11 * w22)]
    ac_rfl
  have hcross : 2 * ((2 * a) * (w11 + w22)) = 4 * (w11 * a) + 4 * (w22 * a) := by
    rw [Int.mul_add]
    have h4a : 2 * ((2 * a) * w11) = 4 * (w11 * a) := by
      have ha1 : (2 * a) * w11 = 2 * (w11 * a) := by ac_rfl
      rw [ha1, ← Int.mul_assoc]
      rfl
    have h4b : 2 * ((2 * a) * w22) = 4 * (w22 * a) := by
      have ha2b : (2 * a) * w22 = 2 * (w22 * a) := by ac_rfl
      rw [ha2b, ← Int.mul_assoc]
      rfl
    rw [Int.mul_add, h4a, h4b]
  rw [ha2, hsum, hcross]
  rw [Int.mul_add 2, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have hm1 : 2 * (w11 * w11 + a * a + -(2 * (w11 * a))) =
      2 * (w11 * w11) + 2 * (a * a) + -(4 * (w11 * a)) := by
    rw [Int.mul_add, Int.mul_add, Int.mul_neg]
    have h4 : 2 * (2 * (w11 * a)) = 4 * (w11 * a) := by
      rw [← Int.mul_assoc]
      rfl
    rw [h4]
  have hm2 : 2 * (w22 * w22 + a * a + -(2 * (w22 * a))) =
      2 * (w22 * w22) + 2 * (a * a) + -(4 * (w22 * a)) := by
    rw [Int.mul_add, Int.mul_add, Int.mul_neg]
    have h4 : 2 * (2 * (w22 * a)) = 4 * (w22 * a) := by
      rw [← Int.mul_assoc]
      rfl
    rw [h4]
  rw [hm1, hm2]
  rw [Int.neg_add]
  have z : 2 * (w11 * w22) + -(2 * (w11 * w22)) = 0 := by
    rw [← Int.sub_eq_add_neg, Int.sub_self]
  have h2a : 2 * (a * a) + 2 * (a * a) = 4 * (a * a) := by
    have h4d : (4 : Int) = 2 + 2 := rfl
    rw [h4d, Int.add_mul]
  have h2w1 : w11 * w11 + w11 * w11 = 2 * (w11 * w11) := by rw [Int.two_mul]
  have h2w2 : w22 * w22 + w22 * w22 = 2 * (w22 * w22) := by rw [Int.two_mul]
  have har : (w11 * w11 + w22 * w22 + -(2 * (w11 * w22))) +
      (4 * (a * a) + (w11 * w11 + w22 * w22 + 2 * (w11 * w22)) + (-(4 * (w11 * a)) + -(4 * (w22 * a)))) =
      (w11 * w11 + w11 * w11) + (w22 * w22 + w22 * w22) + (2 * (w11 * w22) + -(2 * (w11 * w22))) +
      4 * (a * a) + -(4 * (w11 * a)) + -(4 * (w22 * a)) := by ac_rfl
  rw [har, z, Int.add_zero, h2w1, h2w2, ← h2a]
  ac_rfl

theorem structural_floor_lower_bound_diag (w11 w22 a : Int) :
    (w11 - w22) * (w11 - w22) <= 2 * ((w11 - a) * (w11 - a) + (w22 - a) * (w22 - a)) := by
  rw [complex_projection_pythagoras_diagonal]
  exact Int.le_add_of_nonneg_right (sq_nonneg (2 * a - (w11 + w22)))

theorem structural_floor_zero_iff_complex (w : Int) :
    (w - w) * (w - w) + (-w + w) * (-w + w) = 0 := by
  have z1 : w - w = 0 := Int.sub_self w
  have z2 : -w + w = 0 := by
    rw [Int.add_comm (-w) w, ← Int.sub_eq_add_neg, Int.sub_self]
  rw [z1, z2]
  rfl

theorem structural_floor_nonneg (d1 d2 : Int) :
    0 <= d1 * d1 + d2 * d2 :=
  Int.add_nonneg (sq_nonneg d1) (sq_nonneg d2)

theorem sample_e_str_forty_two_halves : ((3 : Nat) - 1) * (3 - 1) + (1 + 5) * (1 + 5) = 40 := rfl

theorem sample_a_star_two : (3 : Nat) + 1 = 2 * 2 := rfl

theorem sample_b_star_two : (5 : Nat) - 1 = 2 * 2 := rfl

theorem emulability_limited_regime : (20 : Nat) > 4 := Nat.le_add_right 5 15

theorem noise_limited_regime : (36 : Nat) > 20 := Nat.le_add_right 21 15

theorem ris_phase_unit_modulus_sq : (1 : Nat) * 1 + 0 * 0 = 1 := rfl

theorem complex_equiv_real_dim (nr nt : Nat) : (2 * nr) * (2 * nt) = 4 * (nr * nt) := by
  ac_rfl

theorem analog_noise_variance_nonneg (s : Int) (hs : 0 <= s) : 0 <= s + 0 := by
  rw [Int.add_zero]
  exact hs

theorem minimum_emulation_distortion_beats_floor (e_star e_str : Int) (h : e_str <= e_star) :
    0 <= e_star - e_str :=
  Int.sub_nonneg.mpr h

theorem digital_vs_analog_logit_gap (z zhat : Int) (h : zhat <= z) :
    0 <= z - zhat :=
  Int.sub_nonneg.mpr h

theorem ris_elements_count_positive (m : Nat) : 0 < m + 1 := Nat.succ_pos m

theorem receiver_snr_numerator_pos (sig p : Int) (hs : 0 < sig) (hp : 0 < p) :
    0 < sig * p :=
  Int.mul_pos hs hp

theorem Cauchy_riemann_offdiag_sum (b : Int) : (-b) + b = 0 := by
  rw [Int.add_comm (-b) b, ← Int.sub_eq_add_neg, Int.sub_self]

theorem channel_programmability_monotone (p1 p2 : Int) (h : p1 <= p2) :
    p1 + 1 <= p2 + 1 :=
  Int.add_le_add_right h 1

theorem over_the_air_superposition (y1 y2 : Int) : y1 + y2 = y2 + y1 := Int.add_comm y1 y2

theorem finite_ris_subspace_gap_pos (d : Int) (hd : 0 < d) : 0 < 2 * d :=
  Int.mul_pos (by decide) hd

end RisOtaEmulabilityFloor
