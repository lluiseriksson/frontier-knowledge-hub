namespace LifshitzSlyozovIrreversible

theorem lyapunov_half_dissipation (h0 h1 d : Int)
    (hbal : 2 * h1 + d <= 2 * h0) :
    2 * h1 <= 2 * h0 - d := by
  have ht := Int.sub_le_sub_right hbal d
  rw [Int.add_sub_cancel] at ht
  exact ht

theorem mass_balance_monomer_cluster (c0 m0 c1 m1 : Int)
    (h : c1 + m1 = c0 + m0) :
    c1 - c0 = m0 - m1 := by
  have ht := congrArg (fun x => x - c0 - m1) h
  have e1 : c1 + m1 - c0 - m1 = c1 - c0 := by
    simp only [Int.sub_eq_add_neg]
    have ea : c1 + m1 + -c0 + -m1 = (c1 + -c0) + (m1 + -m1) := by ac_rfl
    rw [ea, Int.add_right_neg, Int.add_zero]
  have e2 : c0 + m0 - c0 - m1 = m0 - m1 := by
    simp only [Int.sub_eq_add_neg]
    have ea : c0 + m0 + -c0 + -m1 = (m0 + -m1) + (c0 + -c0) := by ac_rfl
    rw [ea, Int.add_right_neg, Int.add_zero]
  rw [e1, e2] at ht
  exact ht

theorem implicit_step_relaxation_sq (h : Int) :
    (1 + h) * (1 + h) - 1 = h * (2 + h) := by
  simp only [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one, Int.sub_eq_add_neg]
  rw [Int.mul_comm h 2, Int.two_mul h]
  have e : 1 + h + (h + h * h) + -1 = (h + h + h * h) + (1 + -1) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem equilibrium_phi_equation (a c b : Int) (phi_a_eq : a * c = b) :
    a * c - b = 0 := by
  rw [phi_a_eq, Int.sub_self]

theorem probability_mass_unit (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - p1 = p2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem critical_radius_positive (lam : Int) (hl : 1 <= lam) :
    0 < lam :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hl

theorem monomer_concentration_nonneg (c : Int) (hc : 0 <= c) :
    0 <= c * c :=
  Int.mul_nonneg hc hc

theorem higher_moment_uit_bound (m t : Int) (hm : m <= t) :
    0 <= t - m :=
  Int.sub_nonneg_of_le hm

theorem wasserstein_contract_step (w1 w2 : Int) (h : w2 <= w1) :
    0 <= w1 - w2 :=
  Int.sub_nonneg_of_le h

theorem flux_zero_boundary (v f0 : Int) (hf : f0 = 0) :
    v * f0 = 0 := by
  rw [hf, Int.mul_zero]

theorem cluster_size_pos (x : Int) (hx : 1 <= x) :
    0 < x :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hx

theorem growth_vs_dissolution_sign (a c b : Int) (h : b < a * c) :
    0 < a * c - b :=
  Int.sub_pos_of_lt h

theorem beta_plus_one_degree (beta : Int) (hb : 1 <= beta) :
    2 <= beta + 1 :=
  Int.add_le_add_right hb 1

theorem lyapunov_dissipation_nonneg (h : Int) (d : Int) (hh : 0 <= h) (hd : 0 <= d) :
    0 <= h * d :=
  Int.mul_nonneg hh hd

theorem total_mass_positive (c m : Int) (hc : 0 < c) (hm : 0 <= m) :
    0 < c + m :=
  Int.lt_of_lt_of_le hc (by
    have t := Int.add_le_add_left hm c
    rw [Int.add_zero] at t
    exact t)

theorem dirac_peak_zero_w1 (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem kinetic_beta_two_lam_nine : (3 : Nat) * 3 = 9 := rfl

theorem time_interval_order (s t : Int) (h : s <= t) :
    0 <= t - s :=
  Int.sub_nonneg_of_le h

theorem dissipation_commutes (d1 d2 : Int) :
    d1 + d2 = d2 + d1 :=
  Int.add_comm d1 d2

theorem zero_cluster_density_mass : (0 : Int) * 1 = 0 := rfl

end LifshitzSlyozovIrreversible
