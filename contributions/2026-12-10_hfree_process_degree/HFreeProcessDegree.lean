namespace HFreeProcessDegree

theorem two_density_deg_exp_cleared (v e : Int) (hv : 2 <= v) (he : 1 <= e) :
    (e - 1) - (v - 2) = e - v + 1 := by
  have _g1 := hv
  have _g2 := he
  have hL : (e - 1) - (v - 2) = e + -v + 1 + (-1 + -1 + 2) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  have hR : e - v + 1 = e + -v + 1 := by
    simp only [Int.sub_eq_add_neg]
  have h0 : (-1 : Int) + -1 + 2 = 0 := rfl
  rw [hL, hR, h0, Int.add_zero]

theorem strictly_two_balanced_k3_lt_k4 :
    (3 - 1) * (4 - 2) < (6 - 1) * (3 - 2) :=
  Nat.lt_of_sub_pos (Nat.zero_lt_succ 0)

theorem strictly_two_balanced_k4_lt_k5 :
    (6 - 1) * (5 - 2) < (10 - 1) * (4 - 2) :=
  Nat.lt_of_sub_pos (Nat.zero_lt_succ 2)

theorem max_degree_exponent_lt_one (v e : Nat) (hv : 3 <= v) (he : 2 <= e) :
    0 < v - 2 ∧ 0 < e - 1 := by
  constructor
  · exact Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (Nat.lt_succ_self 2) hv)
  · exact Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (Nat.lt_succ_self 1) he)

theorem trajectory_kappa_bound_subset (vP dSz remE : Int) (beta : Int)
    (h1 : 0 <= beta) (h2 : 0 <= remE) :
    vP - dSz - beta * remE <= vP - dSz := by
  apply Int.le_of_sub_nonneg
  have hd : (vP - dSz) - (vP - dSz - beta * remE) =
      beta * remE + ((vP - dSz) + -(vP - dSz)) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [hd, Int.add_right_neg, Int.add_zero]
  exact Int.mul_nonneg h1 h2

theorem root_subset_identity (vP eP : Int) :
    (vP - vP) - (eP - eP) = 0 := by
  rw [Int.sub_self, Int.sub_self, Int.sub_self]

theorem nu_surplus_lower_bound (c e a beta sig8 oneB : Int)
    (h : oneB + (a - 1) * beta + sig8 <= c - beta * (e - a)) :
    0 <= (c - beta * (e - a)) - (oneB + (a - 1) * beta + sig8) :=
  Int.sub_nonneg_of_le h

theorem zeta_step_denominator_pos (eH : Nat) (h : 1 <= eH) :
    8 <= 8 * eH := by
  have h1 := Nat.mul_le_mul_left 8 h
  simpa only [Nat.mul_one] using h1

theorem coupling_edge_containment (mGm mGp : Nat) (h : mGm <= mGp) :
    mGm <= mGp := h

theorem eps_below_beta_gap (eps beta : Int) (h : eps < beta) :
    0 < beta - eps :=
  Int.sub_pos_of_lt h

theorem intensity_derivative_sign (eH t : Int) (he : 0 <= eH) (ht : 0 <= t) :
    0 <= eH * t :=
  Int.mul_nonneg he ht

theorem pattern_extension_size (f g : Nat) (h : g <= f) :
    f - g + g = f :=
  Nat.sub_add_cancel h

theorem open_edges_decrease_monotone (o1 o2 : Nat) (h : o2 <= o1) :
    o2 <= o1 := h

theorem clique_edge_count_k4 : (4 : Nat) * 3 / 2 = 6 := rfl

theorem clique_edge_count_k5 : (5 : Nat) * 4 / 2 = 10 := rfl

theorem root_injection_cap_nonneg (s n : Int) (hs : 0 <= s) (hn : 0 <= n) :
    0 <= s * n :=
  Int.mul_nonneg hs hn

theorem balanced_subgraph_edge_monotone (eD eP : Nat) (h : eD <= eP) :
    eD <= eP := h

theorem exponent_margin_sigma_pos (s : Int) (hs : 0 < s) :
    0 < 8 * s :=
  Int.mul_pos (Int.le.intro 7 rfl) hs

theorem triangle_free_mantel_max_edges (n : Nat) :
    (n * n) / 4 <= n * n :=
  Nat.div_le_self (n * n) 4

theorem process_time_step_inc (i : Nat) :
    i < i + 1 :=
  Nat.lt_succ_self i

end HFreeProcessDegree
