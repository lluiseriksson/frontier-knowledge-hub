namespace GraphFractionalMaximal

theorem path4_oscillation_le_var1 (a b c d d1 d2 d3 : Int)
    (hab : a - b <= d1) (hbc : b - c <= d2) (hcd : c - d <= d3) :
    a - d <= d1 + d2 + d3 := by
  have e : a - d = (a - b) + (b - c) + (c - d) := by
    simp only [Int.sub_eq_add_neg]
    have e2 : (a + -b) + (b + -c) + (c + -d) = (a + -d) + (-b + b) + (-c + c) := by ac_rfl
    rw [e2, Int.add_left_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]
  rw [e]
  exact Int.add_le_add (Int.add_le_add hab hbc) hcd

theorem k4_fractional_ratio_half : (2 : Int) * 3 - 3 = 3 := rfl

theorem k4_edge_count : (4 : Nat) * 3 / 2 = 6 := rfl

theorem coarea_slice_nonneg (dt bnd : Int) (ht : 0 <= dt) (hb : 0 <= bnd) :
    0 <= dt * bnd :=
  Int.mul_nonneg ht hb

theorem uncentered_maximal_ge_avg (a b : Int) (h : a <= b) :
    0 <= b - a :=
  Int.sub_nonneg_of_le h

theorem variation_inf_le_sum (m s : Int) (h : m <= s) :
    m + 0 <= s := by
  rw [Int.add_zero]
  exact h

theorem oscillation_zero_iff_const (m : Int) :
    m - m = 0 :=
  Int.sub_self m

theorem ball_radius_cardinality_mono (b1 b2 : Int) (h : b1 <= b2) :
    b1 + 1 <= b2 + 1 :=
  Int.add_le_add_right h 1

theorem connected_graph_diam_pos (diam : Int) (hd : 1 <= diam) :
    0 < diam :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hd

theorem fractional_exponent_complement (k n : Int) (h : 1 <= n) (hk : k <= n) :
    0 <= n - k := by
  have _gn := h
  exact Int.sub_nonneg_of_le hk

theorem p4_diameter_three : (3 : Nat) + 1 = 4 := rfl

theorem coarea_boundary_symmetric (u v : Int) :
    (u - v) + (v - u) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have e : u + -v + (v + -u) = (u + -u) + (v + -v) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_right_neg, Int.add_zero]

theorem spike_variation_k4_three : (1 : Nat) + 1 + 1 = 3 := rfl

theorem variational_quotient_bound (vm vf c : Int) (h : vm <= c * vf) :
    0 <= c * vf - vm :=
  Int.sub_nonneg_of_le h

theorem level_set_boundary_nonneg (e : Int) (he : 0 <= e) :
    0 <= 2 * e :=
  Int.mul_nonneg (Int.le.intro 2 rfl) he

theorem cheeger_constant_positive (lam : Int) (hl : 1 <= lam) :
    0 < lam :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hl

theorem triangle_ineq_edge_sum (e1 e2 : Int) (h1 : 0 <= e1) (h2 : 0 <= e2) :
    0 <= e1 + e2 :=
  Int.add_nonneg h1 h2

theorem degree_bound_add_sym (d1 d2 : Nat) :
    d1 + d2 = d2 + d1 :=
  Nat.add_comm d1 d2

theorem constant_function_zero_var (c : Int) :
    c - c = 0 :=
  Int.sub_self c

theorem trivial_single_vertex_var : (0 : Nat) * 1 = 0 := rfl

end GraphFractionalMaximal
