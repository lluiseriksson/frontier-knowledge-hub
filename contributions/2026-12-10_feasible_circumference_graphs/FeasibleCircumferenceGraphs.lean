namespace FeasibleCircumferenceGraphs

theorem w_n_k_s_vertex_partition (n l s : Int)
    (hs1 : 2 * s <= l) (hs2 : l <= n + s) :
    s + (n - l + s) + (l - 2 * s) = n := by
  have _g1 := hs1
  have _g2 := hs2
  simp only [Int.sub_eq_add_neg]
  rw [Int.two_mul s, Int.neg_add]
  have e : s + (n + -l + s) + (l + (-s + -s)) =
      n + (s + -s) + (s + -s) + (-l + l) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_left_neg, Int.add_zero, Int.add_zero, Int.add_zero]

theorem erdos_gallai_cleared (e c n : Int) (h : 2 * e <= c * (n - 1)) :
    0 <= c * (n - 1) - 2 * e :=
  Int.sub_nonneg_of_le h

theorem alpha_beta_complement (a b : Int) (h : a + b = 1) :
    1 - a = b := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem clique_block_nonneg (l s : Int) (h : 2 * s <= l) :
    0 <= l - 2 * s :=
  Int.sub_nonneg_of_le h

theorem isolated_block_nonneg (n l s : Int) (h : l <= n + s) :
    0 <= n - l + s := by
  have hs := Int.sub_nonneg_of_le h
  rw [Int.sub_eq_add_neg] at hs
  rw [Int.sub_eq_add_neg]
  have ec : n + s + -l = n + -l + s := by ac_rfl
  rw [ec] at hs
  exact hs

theorem circumference_ge_two_deg (c d : Int) (hd : 2 <= d) (hc : 2 * d <= c) :
    4 <= c :=
  Int.le_trans (Int.mul_le_mul_of_nonneg_left hd (Int.le.intro 2 rfl)) hc

theorem extremal_w_10_7_3_edges :
    (4 : Nat) * 3 / 2 + 3 * (10 - 7 + 3) = 24 := rfl

theorem extremal_w_10_7_2_edges :
    (5 : Nat) * 4 / 2 + 2 * (10 - 7 + 2) = 20 := rfl

theorem clique_edges_formula_monotone (k1 k2 : Nat) (h : k1 <= k2) :
    k1 * (k1 - 1) <= k2 * (k2 - 1) :=
  Nat.mul_le_mul h (Nat.sub_le_sub_right h 1)

theorem feasible_max_endpoint (vd vs vt : Int) (h1 : vs <= vt) :
    vd + vs <= vd + vt :=
  Int.add_le_add_left h1 vd

theorem spectral_radius_pos_gap (r1 r2 : Int) (h : r1 <= r2) :
    0 <= r2 - r1 :=
  Int.sub_nonneg_of_le h

theorem pk_free_circumference_bound (c k : Int) (h : c < k + 1) :
    c <= k :=
  Int.lt_add_one_iff.mp h

theorem min_degree_half_floor (c : Nat) :
    2 * (c / 2) <= c :=
  Nat.mul_div_le c 2

theorem graph_order_exceeds_circ (n c : Int) (h : c <= n - 1) :
    c + 1 <= n := by
  have ht := Int.add_le_add_right h 1
  rw [Int.sub_add_cancel] at ht
  exact ht

theorem isolated_cross_edges_nonneg (s m : Int) (hs : 0 <= s) (hm : 0 <= m) :
    0 <= s * m :=
  Int.mul_nonneg hs hm

theorem two_connected_deg_ge_two (d : Nat) (h : 2 <= d) :
    0 < d :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 1) h

theorem degree_sum_twice_edges (e : Nat) :
    (2 * e) % 2 = 0 := by
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left e 2

theorem weak_feasible_sub_order (d s t : Int) (h1 : d <= s) (h2 : s <= t) :
    d <= t :=
  Int.le_trans h1 h2

theorem erdos_gallai_k3_cycle : (3 : Nat) * 1 = 3 := rfl

theorem zero_edge_empty_clique : (0 : Nat) * 0 / 2 = 0 := rfl

end FeasibleCircumferenceGraphs
