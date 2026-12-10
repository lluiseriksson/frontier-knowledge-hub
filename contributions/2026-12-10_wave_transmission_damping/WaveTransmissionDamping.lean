namespace WaveTransmissionDamping

theorem energy_dissipation_noninc (e0 e1 diss : Int)
    (hbal : e1 - e0 = -diss) (hd : 0 <= diss) :
    e1 <= e0 := by
  have hn : e1 - e0 <= 0 := by
    rw [hbal]
    have ht := Int.add_le_add_right hd (-diss)
    rw [Int.zero_add, Int.add_right_neg] at ht
    exact ht
  have ht := Int.add_le_add_right hn e0
  rw [Int.sub_add_cancel, Int.zero_add] at ht
  exact ht

theorem energy_two_domain_nonneg (y2 u2 k z2 w2 : Int)
    (hy : 0 <= y2) (hu : 0 <= u2) (hk : 0 <= k) (hz : 0 <= z2) (hw : 0 <= w2) :
    0 <= (y2 + u2) + (k * z2 + w2) :=
  Int.add_nonneg (Int.add_nonneg hy hu) (Int.add_nonneg (Int.mul_nonneg hk hz) hw)

theorem midpoint_energy_difference (k q0 q1 v0 v1 : Int) :
    (k * q1 * q1 + v1 * v1) - (k * q0 * q0 + v0 * v0) =
      k * (q1 * q1 - q0 * q0) + (v1 * v1 - v0 * v0) := by
  simp only [Int.sub_eq_add_neg, Int.mul_add]
  simp only [Int.mul_neg, Int.neg_add]
  have e : k * q1 * q1 + v1 * v1 + (-(k * q0 * q0) + -(v0 * v0)) =
      k * (q1 * q1) + -(k * (q0 * q0)) + (v1 * v1 + -(v0 * v0)) := by
    rw [Int.mul_assoc k q1 q1, Int.mul_assoc k q0 q0]
    ac_rfl
  rw [e]

theorem difference_of_squares_id (a b : Int) :
    (a - b) * (a + b) = a * a - b * b := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul]
  have c : -(b * a) + a * b = 0 := by
    rw [Int.mul_comm b a, Int.add_left_neg]
  have e : a * a + -(b * a) + (a * b + -(b * b)) = a * a + -(b * b) + (-(b * a) + a * b) := by ac_rfl
  rw [e, c, Int.add_zero]

theorem interface_flux_transmission (k dz1 dz2 : Int)
    (h : dz1 = dz2) :
    k * dz1 = k * dz2 := by
  rw [h]

theorem localized_damping_nonpos (d0 w2 : Int) (hd : 0 <= d0) (hw : 0 <= w2) :
    -(d0 * w2) <= 0 := by
  have hm := Int.mul_nonneg hd hw
  have ht := Int.add_le_add_right hm (-(d0 * w2))
  rw [Int.zero_add, Int.add_right_neg] at ht
  exact ht

theorem harmonic_decay_denom_pos (t : Int) (ht : 0 <= t) :
    2 <= 2 + t := by
  have t1 := Int.add_le_add_left ht 2
  rw [Int.add_zero] at t1
  exact t1

theorem contraction_semigroup_bound (u0 ut : Int) (h : ut <= u0) :
    0 <= u0 - ut :=
  Int.sub_nonneg_of_le h

theorem resolvent_exp_growth_pos (beta : Int) (hb : 0 <= beta) :
    1 <= 1 + beta := by
  have t1 := Int.add_le_add_left hb 1
  rw [Int.add_zero] at t1
  exact t1

theorem elliptic_h2_reg_bound (f h1 : Int) (hf : 0 <= f) (hh : 0 <= h1) :
    0 <= f + h1 :=
  Int.add_nonneg hf hh

theorem dirichlet_boundary_zero_trace (u : Int) (hu : u = 0) :
    u * u = 0 := by
  rw [hu, Int.mul_zero]

theorem kinetic_potential_balance (ek ep : Int) :
    ek + ep = ep + ek :=
  Int.add_comm ek ep

theorem wave_speed_positive (k : Int) (hk : 1 <= k) :
    0 < k :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hk

theorem crank_nicolson_step_denom (hd k2 : Int) (h1 : 0 <= hd) (h2 : 0 <= k2) :
    2 <= 2 + hd + k2 := by
  have hs := Int.add_nonneg h1 h2
  have ht := Int.add_le_add_left hs 2
  rw [Int.add_zero, ← Int.add_assoc] at ht
  exact ht

theorem damped_region_subset_bound (om1 om2 : Int) (h : om1 <= om2) :
    om1 + 1 <= om2 + 1 :=
  Int.add_le_add_right h 1

theorem transmission_energy_conservation_undamped (e0 e1 : Int) (h : e1 - e0 = 0) :
    e1 = e0 := by
  have ht := congrArg (fun x => x + e0) h
  rw [Int.sub_add_cancel, Int.zero_add] at ht
  exact ht

theorem spectral_band_margin (r1 r2 : Int) (h : r2 <= r1) :
    0 <= r1 - r2 :=
  Int.sub_nonneg_of_le h

theorem log_rate_majorant_one : (1 : Int) + 1 = 2 := rfl

theorem h1_h2_harmonic_sum : (6 : Nat) + 3 = 9 := rfl

theorem zero_displacement_energy : (0 : Int) * 0 + 0 * 0 = 0 := rfl

end WaveTransmissionDamping
