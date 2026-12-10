namespace HlMaximalGraphVariation

theorem kn_hl_constant_monotone (n m : Int)
    (hn : 2 <= n) (hnm : n <= m) :
    (n - 1) * m <= (m - 1) * n := by
  have _gn := hn
  rw [Int.sub_mul, Int.sub_mul, Int.one_mul, Int.one_mul, Int.mul_comm m n]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (by
    have ht := Int.add_le_add_right hnm (-n + -m)
    have e1 : n + (-n + -m) = -m := by
      rw [← Int.add_assoc, Int.add_right_neg, Int.zero_add]
    have e2 : m + (-n + -m) = -n := by
      have ea : m + (-n + -m) = -n + (m + -m) := by ac_rfl
      rw [ea, Int.add_right_neg, Int.add_zero]
    rw [e1, e2] at ht
    exact ht) (n * m)

theorem extremal_indicator_range_unit (n : Int) (hn : 2 <= n) :
    1 <= n - 1 :=
  Int.sub_le_sub_right hn 1

theorem equ32_eta_cleared (eta d1 d2 : Int)
    (h : 6 * eta <= 3 * d1 + d2) :
    0 <= (3 * d1 + d2) - 6 * eta :=
  Int.sub_nonneg_of_le h

theorem graph_order_ge_two (n : Int) (h : 2 <= n) :
    0 < n :=
  Int.lt_of_lt_of_le (Int.le.intro 1 rfl) h

theorem coarea_variation_nonneg (p bnd : Int) (hp : 0 <= p) (hb : 0 <= bnd) :
    0 <= p * bnd :=
  Int.mul_nonneg hp hb

theorem uncentered_avg_le_max (avg mx : Int) (h : avg <= mx) :
    0 <= mx - avg :=
  Int.sub_nonneg_of_le h

theorem equ51_factor_positive (n : Int) (hn : 3 <= n) :
    1 <= n - 2 :=
  Int.sub_le_sub_right hn 2

theorem oscillation_unit_box (h : Int) (h0 : 0 <= h) (h1 : h <= 1) :
    0 <= h ∧ h <= 1 :=
  ⟨h0, h1⟩

theorem complete_graph_edges (n : Nat) :
    n * (n - 1) = (n - 1) * n :=
  Nat.mul_comm n (n - 1)

theorem diamond_missing_edge_count : (4 : Nat) * 3 / 2 - 1 = 5 := rfl

theorem indicator_spike_var1 (n : Int) (hn : 2 <= n) :
    0 < n - 1 :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) (Int.sub_le_sub_right hn 1)

theorem ball_volume_nonempty (b : Int) (hb : 1 <= b) :
    0 < b :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hb

theorem kappa_boundary_bound (k osc : Int) (hk : 0 <= k) (ho : 0 <= osc) :
    0 <= k * osc :=
  Int.mul_nonneg hk ho

theorem edge_difference_abs_sym (u v : Int) :
    (u - v) + (v - u) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have e : u + -v + (v + -u) = (u + -u) + (v + -v) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_right_neg, Int.add_zero]

theorem vertex_subset_proper (a n : Nat) (h1 : 1 <= a) (h2 : a < n) :
    1 < n :=
  Nat.lt_of_le_of_lt h1 h2

theorem sharp_bound_sandwich (l c u : Int) (h1 : l <= c) (h2 : c <= u) :
    l <= u :=
  Int.le_trans h1 h2

theorem even_graph_order_two (k : Nat) :
    (2 * k) % 2 = 0 := by
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left k 2

theorem shift_invariance_var (a b c : Int) :
    (a + c) - (b + c) = a - b := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have e : a + c + (-b + -c) = (a + -b) + (c + -c) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem k2_maximal_half_cleared : (2 : Int) * 1 = 2 := rfl

theorem trivial_constant_zero_var : (0 : Int) * 1 = 0 := rfl

end HlMaximalGraphVariation
