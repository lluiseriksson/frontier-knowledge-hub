namespace ComplexMongeAmpere

theorem barrier_sandwich_lower_diff (v pb u : Int)
    (hv : v <= 0) (hl : v + pb <= u) (hu : u <= pb) :
    0 <= pb - u := by
  have _gv := hv
  have _gl := hl
  exact Int.sub_nonneg_of_le hu

theorem barrier_sandwich_slack (v pb u : Int)
    (hl : v + pb <= u) :
    0 <= u - (v + pb) :=
  Int.sub_nonneg_of_le hl

theorem psh_subsolution_below_envelope (v pb : Int) (hv : v <= 0) :
    v + pb <= pb := by
  have ht := Int.add_le_add_right hv pb
  rw [Int.zero_add] at ht
  exact ht

theorem stability_bound_triangle (err d w : Int)
    (h1 : err <= d + w) (hd : 0 <= d) (hw : 0 <= w) :
    0 <= d + w ∧ err <= d + w :=
  ⟨Int.add_nonneg hd hw, h1⟩

theorem bounded_perturbation_sym_gap (mu nu m : Int)
    (h1 : mu <= nu + m) (h2 : nu <= mu + m) :
    0 <= m := by
  have hsum := Int.add_le_add h1 h2
  have e : nu + m + (mu + m) = (mu + nu) + 2 * m := by
    rw [Int.two_mul]
    ac_rfl
  rw [e] at hsum
  have ht := Int.add_le_add_right hsum (-(mu + nu))
  have eL : mu + nu + -(mu + nu) = 0 := Int.add_right_neg (mu + nu)
  have eR : mu + nu + 2 * m + -(mu + nu) = 2 * m + (mu + nu + -(mu + nu)) := by ac_rfl
  rw [eL, eR, Int.add_right_neg, Int.add_zero] at ht
  match m with
  | Int.ofNat k => exact Int.natCast_nonneg k
  | Int.negSucc k =>
    have hneg : 2 * Int.negSucc k < 0 := by
      change 2 * -(Int.ofNat (k + 1)) < 0
      rw [Int.mul_neg]
      have hp : (0 : Int) < 2 * Int.ofNat (k + 1) := by
        have h1 : (0 : Int) < 2 := Int.le.intro 1 rfl
        have hk : (0 : Int) < Int.ofNat (k + 1) := by
          have t := Int.add_le_add_right (Int.natCast_nonneg k) 1
          rw [Int.zero_add] at t
          exact Int.lt_of_lt_of_le (Int.le.intro 0 rfl) t
        exact Int.mul_pos h1 hk
      have hs := Int.add_lt_add_right hp (-(2 * Int.ofNat (k + 1)))
      rw [Int.zero_add, Int.add_right_neg] at hs
      exact hs
    exact False.elim (Int.lt_irrefl 0 (Int.lt_of_le_of_lt ht hneg))

theorem perturbation_metric_triangle (mu nu rho m1 m2 : Int)
    (h1 : mu <= nu + m1) (h2 : nu <= rho + m2) :
    mu <= rho + (m1 + m2) := by
  have h1p := Int.le_trans h1 (Int.add_le_add_right h2 m1)
  have e : rho + m2 + m1 = rho + (m1 + m2) := by ac_rfl
  rw [e] at h1p
  exact h1p

theorem strict_psh_base_pos (z2 : Int) (hz : 0 <= z2) :
    0 <= z2 + 0 := by
  rw [Int.add_zero]
  exact hz

theorem weak_peak_strictly_negative (u : Int) (hu : u < 0) :
    0 < -u := by
  have ht := Int.add_lt_add_right hu (-u)
  rw [Int.zero_add, Int.add_right_neg] at ht
  exact ht

theorem monge_ampere_measure_nonneg (m1 m2 : Int) (h1 : 0 <= m1) (h2 : 0 <= m2) :
    0 <= m1 + m2 :=
  Int.add_nonneg h1 h2

theorem max_error_ge_left (m w1 w2 : Int)
    (h : w1 <= m) (h2 : w2 <= m) :
    w1 <= m := by
  have _g := h2
  exact h

theorem max_error_ge_right (m w1 w2 : Int)
    (h : w1 <= m) (h2 : w2 <= m) :
    w2 <= m := by
  have _g := h
  exact h2

theorem comparison_principle_domination (u v : Int) (h : v <= u) :
    0 <= u - v :=
  Int.sub_nonneg_of_le h

theorem b_regular_exhaustion_monotone (r1 r2 : Int) (h : r1 <= r2) :
    0 <= r2 - r1 :=
  Int.sub_nonneg_of_le h

theorem boundary_data_sup_shift (f h s : Int) (hs : f <= h + s) :
    f - h <= s := by
  have ht := Int.add_le_add_right hs (-h)
  have e : h + s + -h = s + (h + -h) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero, ← Int.sub_eq_add_neg] at ht
  exact ht

theorem volume_form_power_nonneg (w n : Int) (hw : 0 <= w) (hn : 0 <= n) :
    0 <= w * n :=
  Int.mul_nonneg hw hn

theorem dirichlet_uniqueness_gap (u1 u2 : Int)
    (h1 : u1 <= u2) (h2 : u2 <= u1) :
    u1 = u2 :=
  Int.le_antisymm h1 h2

theorem local_subsolution_scale (c w : Int) (hc : 0 <= c) (hw : 0 <= w) :
    0 <= c * w :=
  Int.mul_nonneg hc hw

theorem orbit_shift_vanishing_bound (ug u e : Int)
    (h1 : u - e <= ug) (h2 : ug <= u + e) :
    u - e <= u + e :=
  Int.le_trans h1 h2

theorem boundary_zero_trace : (0 : Int) - 0 = 0 := rfl

theorem zero_measure_constant_sol (f : Int) :
    0 + f = f :=
  Int.zero_add f

end ComplexMongeAmpere
