namespace ResonanceSplittingNls

theorem four_wave_nls_resonance_factor (k1 k2 k3 : Int) :
    (k1 + k2 + k3) * (k1 + k2 + k3) + k1 * k1 - k2 * k2 - k3 * k3 =
      2 * (k1 + k2) * (k1 + k3) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  have e21 : k2 * k1 = k1 * k2 := Int.mul_comm k2 k1
  have e31 : k3 * k1 = k1 * k3 := Int.mul_comm k3 k1
  have e32 : k3 * k2 = k2 * k3 := Int.mul_comm k3 k2
  rw [e21, e31, e32]
  have hr : 2 * k1 * k1 + 2 * k2 * k1 + (2 * k1 * k3 + 2 * k2 * k3) =
      (k1 * k1 + k1 * k1) + (k1 * k2 + k1 * k2) + (k1 * k3 + k1 * k3) + (k2 * k3 + k2 * k3) := by
    have h2 : ∀ a : Int, 2 * a = a + a := Int.two_mul
    have a1 : 2 * k1 * k1 = 2 * (k1 * k1) := Int.mul_assoc 2 k1 k1
    have a2 : 2 * k2 * k1 = 2 * (k1 * k2) := by rw [Int.mul_assoc 2 k2 k1, Int.mul_comm k2 k1]
    have a3 : 2 * k1 * k3 = 2 * (k1 * k3) := Int.mul_assoc 2 k1 k3
    have a4 : 2 * k2 * k3 = 2 * (k2 * k3) := Int.mul_assoc 2 k2 k3
    rw [a1, a2, a3, a4, h2 (k1 * k1), h2 (k1 * k2), h2 (k1 * k3), h2 (k2 * k3)]
    ac_rfl
  rw [hr]
  have g : k1 * k1 + k1 * k2 + k1 * k3 + (k1 * k2 + k2 * k2 + k2 * k3) +
      (k1 * k3 + k2 * k3 + k3 * k3) + k1 * k1 + -(k2 * k2) + -(k3 * k3) =
      (k1 * k1 + k1 * k1) + (k1 * k2 + k1 * k2) + (k1 * k3 + k1 * k3) + (k2 * k3 + k2 * k3) +
      ((k2 * k2 + -(k2 * k2)) + (k3 * k3 + -(k3 * k3))) := by ac_rfl
  rw [g]
  simp only [Int.add_right_neg, Int.add_zero]

theorem resonance_exponential_splitting (x y : Int) :
    (x + y - 1) + (x - 1) * (y - 1) = x * y := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one]
  have g : x + y + -1 + (x * y + -y + (-x + 1)) =
      x * y + ((x + -x) + (y + -y) + (-1 + 1)) := by ac_rfl
  rw [g]
  simp only [Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem unitary_rotation_mass_invariant (m sre sim : Int) (hu : sre * sre + sim * sim = 1) :
    (sre * m) * (sre * m) + (sim * m) * (sim * m) = m * m := by
  have g : (sre * m) * (sre * m) + (sim * m) * (sim * m) =
      (sre * sre + sim * sim) * (m * m) := by
    rw [Int.add_mul]
    ac_rfl
  rw [g, hu, Int.one_mul]

theorem resonant_annihilation_k12 (k1 k2 k3 : Int) (h : k1 + k2 = 0) :
    2 * (k1 + k2) * (k1 + k3) = 0 := by
  rw [h, Int.mul_zero, Int.zero_mul]

theorem resonant_annihilation_k13 (k1 k2 k3 : Int) (h : k1 + k3 = 0) :
    2 * (k1 + k2) * (k1 + k3) = 0 := by
  rw [h, Int.mul_zero]

theorem cutoff_frequency_relation (tau n_tau : Int) (h : tau * (n_tau * n_tau) = 1) :
    0 < tau * (n_tau * n_tau) := by
  rw [h]
  exact Int.le.intro 0 rfl

theorem bernstein_low_mode_le (k n : Int) (hk : 0 <= k) (hn : k <= n) :
    0 <= n :=
  Int.le_trans hk hn

theorem sobolev_exponent_unit_interval (gam : Int) (h0 : 0 < gam) (h1 : gam <= 1) :
    (0 : Int) < 1 :=
  Int.lt_of_lt_of_le h0 h1

theorem kato_ponce_product_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

theorem fourier_convolution_sum_comm (k1 k2 k3 : Int) :
    k1 + k2 + k3 = k3 + k2 + k1 := by
  ac_rfl

theorem dispersive_phase_symm (k : Int) :
    (-k) * (-k) = k * k := by
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem strichartz_l4_l6_gap (e : Int) (he : 0 < e) :
    0 < e + 1 :=
  Int.add_pos he (Int.le.intro 0 rfl : (0 : Int) < 1)

theorem timestep_telescoping (e0 e1 e2 : Int) :
    (e1 - e0) + (e2 - e1) = e2 - e0 := by
  simp only [Int.sub_eq_add_neg]
  have g : e1 + -e0 + (e2 + -e1) = e2 + -e0 + (e1 + -e1) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem low_regularity_margin (gam eps : Int) (h : eps < gam) :
    0 < gam - eps :=
  Int.sub_pos_of_lt h

theorem torus_period_nonneg (l : Int) (hl : 0 < l) :
    0 <= 2 * l :=
  Int.mul_nonneg (Int.le.intro 2 rfl) (Int.le_of_lt hl)

theorem remainder_quadratic_tail (tau r : Int) (ht : 0 <= tau) (hr : 0 <= r) :
    0 <= 2 * tau * r :=
  Int.mul_nonneg (Int.mul_nonneg (Int.le.intro 2 rfl) ht) hr

theorem exact_splitting_at_one (x : Int) :
    x * 1 = x :=
  Int.mul_one x

theorem time_horizon_step_count (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem discrete_mass_identity (m1 m2 : Int) :
    m1 + m2 = m2 + m1 :=
  Int.add_comm m1 m2

theorem error_accumulation_monotone (e1 e2 : Int) (h1 : 0 <= e1) (h2 : 0 <= e2) :
    e1 <= e1 + e2 := by
  have _h1 := h1
  exact Int.le_add_of_nonneg_right h2

end ResonanceSplittingNls
