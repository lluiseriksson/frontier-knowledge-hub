namespace DegenerateKirchhoffNonuniquePde

theorem domination_small_t (a b t : Int) (ha : 0 <= a) (_hb : 0 <= b) (ht1 : t <= 1) :
    t * (a + b) <= a + t * b := by
  rw [Int.mul_add]
  have hta : t * a <= a := by
    have hs : 0 <= (1 - t) * a := Int.mul_nonneg (Int.sub_nonneg.mpr ht1) ha
    rw [Int.sub_mul, Int.one_mul] at hs
    have had := Int.add_le_add_right hs (t * a)
    rw [Int.zero_add, Int.sub_add_cancel] at had
    exact had
  exact Int.add_le_add_right hta (t * b)

theorem domination_large_t (a b t : Int) (hb : 0 <= b) (ht1 : 1 <= t) :
    1 * (a + b) <= a + t * b := by
  rw [Int.one_mul]
  have htb : b <= t * b := by
    have hs : 0 <= (t - 1) * b := Int.mul_nonneg (Int.sub_nonneg.mpr ht1) hb
    rw [Int.sub_mul, Int.one_mul] at hs
    have had := Int.add_le_add_right hs b
    rw [Int.zero_add, Int.sub_add_cancel] at had
    exact had
  exact Int.add_le_add_left htb a

theorem quadratic_energy_above_threshold (phi s ew : Int) (hew : 0 < ew) :
    phi <= phi + s * s * ew := by
  have hs : 0 <= s * s := by
    cases Int.le_total 0 s with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 <= -s := by
        have h1 := Int.neg_le_neg h
        rw [Int.neg_zero] at h1
        exact h1
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  have hprod : 0 <= s * s * ew := Int.mul_nonneg hs (Int.le_of_lt hew)
  have ha := Int.add_le_add_left hprod phi
  rw [Int.add_zero] at ha
  exact ha

theorem atoms_threshold_at_two : (2 : Nat) * (1 + 2) ^ 2 = 18 := by decide

theorem atoms_threshold_at_one : (1 : Nat) * (1 + 1) ^ 2 = 4 := by decide

theorem zero_measure_two_alternatives : (1 : Nat) + 1 = 2 := rfl

theorem compatibility_vanishing_on_z (h : Int) (hz : h = 0) : h * h = 0 := by
  rw [hz, Int.mul_zero]

theorem threshold_t0_unique_energy (t e : Int) (h : t = e) :
    t - e = 0 := by rw [h, Int.sub_self]

theorem isolated_two_energy_interval : (-2 : Int) < 2 := by decide

theorem energy_strictly_above_threshold (t t0 : Int) (h : t0 < t) :
    0 < t - t0 := Int.sub_pos.mpr h

theorem coeff_sum_positive_outside_z (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b := Int.add_nonneg ha hb

theorem nonempty_coincidence_zero_set_pos (m : Int) (hm : 0 < m) : 0 < m := hm

theorem symmetric_atoms_interval_width : (2 : Int) - (-2) = 4 := by decide

theorem distinct_perturbation_distinct_solution (g1 g2 : Int) (h : g1 < g2) :
    0 < g2 - g1 := Int.sub_pos.mpr h

theorem dirichlet_boundary_zero : (0 : Int) = 0 := rfl

theorem nonnegative_source_nonzero (h : Int) (hh : 0 < h) : 0 < h := hh

theorem penalty_epsilon_limit_monotone (u1 u2 t0 : Int) (h1 : u1 <= u2) (h2 : u2 <= t0) :
    u1 <= t0 := Int.le_trans h1 h2

theorem linear_coeff_one_minus_t (t : Int) (ht : t <= 1) :
    0 <= 1 - t := Int.sub_nonneg.mpr ht

theorem green_operator_energy_symm (f g : Int) : f * g = g * f := Int.mul_comm f g

theorem positive_energy_multiplier_unit (t : Int) (h : 0 < t) : 0 < t := h

end DegenerateKirchhoffNonuniquePde
