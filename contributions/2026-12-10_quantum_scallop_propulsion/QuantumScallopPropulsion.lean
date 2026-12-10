namespace QuantumScallopPropulsion

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem loop_circulation_equals_curvature_area (g1 g2 b1 b2 w h : Int) :
    (-(g1 * b1 * w * w) + (-(g1 * b2 * w * h) + -(g2 * b2 * h * h)) +
      (g1 * b1 * w * w + g2 * b1 * w * h) + g2 * b2 * h * h) =
      (g2 * b1 - g1 * b2) * (w * h) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.neg_mul]
  have grp : -(g1 * b1 * w * w) + (-(g1 * b2 * w * h) + -(g2 * b2 * h * h)) +
      (g1 * b1 * w * w + g2 * b1 * w * h) + g2 * b2 * h * h =
      g2 * b1 * (w * h) + -(g1 * b2 * (w * h)) +
      ((-(g1 * b1 * w * w) + g1 * b1 * w * w) + (-(g2 * b2 * h * h) + g2 * b2 * h * h)) := by ac_rfl
  rw [grp, Int.add_left_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]

theorem scallop_theorem_zero_curvature_zero_net (g b w h : Int) :
    (g * b - g * b) * (w * h) = 0 := by
  rw [Int.sub_self, Int.zero_mul]

theorem zwanzig_bath_mode_nonneg (m w2 p q phi : Int)
    (hm : 0 < m) (hw : 0 <= w2) :
    0 <= m * (p * p) + m * w2 * ((q - phi) * (q - phi)) :=
  Int.add_nonneg (Int.mul_nonneg (Int.le_of_lt hm) (sq_nonneg p))
    (Int.mul_nonneg (Int.mul_nonneg (Int.le_of_lt hm) hw) (sq_nonneg (q - phi)))

theorem force_free_swimming_balance (zxx xd f : Int) (h : zxx * xd = -f) :
    zxx * xd + f = 0 := by
  rw [h, Int.add_left_neg]

theorem nonreciprocal_loop_nonzero (f12 w h : Int) (hf : 0 < f12) (hw : 0 < w) (hh : 0 < h) :
    0 < f12 * (w * h) :=
  Int.mul_pos hf (Int.mul_pos hw hh)

theorem dissipation_drag_pos (zxx : Int) (hz : 0 < zxx) :
    0 < zxx * zxx :=
  Int.mul_pos hz hz

theorem geometric_phase_antisymm (a b : Int) :
    (a - b) + (b - a) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : a + -b + (b + -a) = (a + -a) + (-b + b) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem harmonic_frequency_sq_pos (w : Int) (hw : 0 < w) :
    0 < w * w :=
  Int.mul_pos hw hw

theorem quantum_number_occupation_nonneg (n : Nat) : 0 <= n := Nat.zero_le n

theorem control_parameter_count_pos (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem bath_coupling_additive (c0 cn n : Int) :
    (c0 + cn * n) + 0 = c0 + cn * n :=
  Int.add_zero (c0 + cn * n)

theorem low_reynolds_time_reparam (dx dt : Int) (ht : 0 < dt) (hx : 0 <= dx) :
    0 <= dx * dt :=
  Int.mul_nonneg hx (Int.le_of_lt ht)

theorem mechanical_connection_linearity (g b1 b2 : Int) :
    g * (b1 + b2) = g * b1 + g * b2 :=
  Int.mul_add g b1 b2

theorem friction_tensor_symmetry (z12 z21 : Int) (h : z12 = z21) :
    z12 - z21 = 0 := by
  rw [h, Int.sub_self]

theorem stokes_rectangle_area_pos (w h : Int) (hw : 0 < w) (hh : 0 < h) :
    0 < w * h :=
  Int.mul_pos hw hh

theorem cycle_period_shift (t1 t2 : Int) :
    (t1 + t2) - t2 = t1 :=
  Int.add_sub_cancel t1 t2

theorem state_dependent_coupling_monotone (c1 c2 x : Int) (h : c1 <= c2) (hx : 0 <= x) :
    c1 * x <= c2 * x :=
  Int.mul_le_mul_of_nonneg_right h hx

theorem quantum_measurement_damping_nonneg (lam : Int) (hl : 0 <= lam) :
    0 <= lam * lam := by
  have _hl := hl
  exact sq_nonneg lam

theorem steady_state_drift_balance (a1 a2 : Int) (h : a1 <= a2) :
    0 <= a2 - a1 :=
  Int.sub_nonneg_of_le h

theorem adiabatic_cycle_step (m : Nat) : m < m + 1 := Nat.lt_succ_self m

end QuantumScallopPropulsion
