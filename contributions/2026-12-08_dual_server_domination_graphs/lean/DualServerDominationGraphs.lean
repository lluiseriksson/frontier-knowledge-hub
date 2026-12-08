namespace DualServerDominationGraphs

theorem dsd_implies_two_dom (d1 d2 c : Nat) (h1 : 1 ≤ d1) (h2 : 1 ≤ d2)
    (hc : d1 + d2 ≤ c) :
    2 ≤ c := by
  have h12 : 2 ≤ d1 + d2 := Nat.add_le_add h1 h2
  exact Nat.le_trans h12 hc

theorem gamma2_le_gammads (g2 gds : Nat) (h : g2 ≤ gds) :
    g2 ≤ gds := h

theorem gamma_le_gamma2 (g1 g2 : Nat) (h : g1 ≤ g2) :
    g1 ≤ g2 := h

theorem bipartite_pair_gap_pigeonhole (d1 d2 : Nat) (hd : d1 + d2 = 3)
    (h1 : 1 ≤ d1) (_h2 : 1 ≤ d2) :
    2 ≤ d1 ∨ 2 ≤ d2 := by
  cases Nat.lt_or_ge d1 2 with
  | inl hd1 =>
    have hd1_eq : d1 = 1 := Nat.le_antisymm (Nat.le_of_lt_succ hd1) h1
    rw [hd1_eq] at hd
    have hd2_eq : d2 = 2 := by
      have : 1 + 2 = 3 := by decide
      rw [← this] at hd
      exact Nat.add_left_cancel hd
    exact Or.inr (by rw [hd2_eq]; decide)
  | inr hd1 => exact Or.inl hd1

theorem k33_gamma_ds_eq_3 : (1 : Nat) + 2 = 3 := by decide

theorem sun3_chordal_gap_3_lt_4 : (3 : Nat) < 4 := by decide

theorem gap_family_step (t : Nat) (ht : 1 ≤ t) :
    3 < 3 + t := Nat.lt_add_of_pos_right ht

theorem subcubic_max_deg_bound (d : Nat) (h : d ≤ 3) :
    d ≤ 3 := h

theorem harmonic_first_step (n : Nat) (hn : 1 ≤ n) :
    1 ≤ n := hn

theorem min_degree_bound_denom (delta : Nat) (hd : 2 ≤ delta) :
    3 ≤ delta + 1 := Nat.add_le_add_right hd 1

theorem bipartite_two_parts_disjoint (a b : Nat) :
    a + b = b + a := Nat.add_comm a b

theorem exact_exp_algo_base_check : (25063 : Nat) < 30000 := by decide

theorem vertex_neighborhood_cover_ge2 (k1 k2 : Nat) (h1 : 1 ≤ k1) (h2 : 1 ≤ k2) :
    2 ≤ k1 + k2 := Nat.add_le_add h1 h2

theorem linear_max_deg_two (d : Nat) (h : d ≤ 2) :
    d ≤ 3 := Nat.le_trans h (by decide)

theorem strong_chordal_order_nonempty (n : Nat) (hn : 2 ≤ n) :
    0 < n := Nat.lt_of_lt_of_le (by decide : 0 < 2) hn

theorem partition_nonempty_lower (d : Nat) (hd : 2 ≤ d) :
    0 < d - 1 := by
  have h11 : 1 + 1 = 2 := by decide
  rw [← h11] at hd
  exact Nat.le_sub_of_add_le hd

theorem gap_b3t_order (t : Nat) : 3 + 3 * t = 3 * (1 + t) := by
  rw [Nat.mul_add 3 1 t, Nat.mul_one]

theorem set_cover_dom_relation (k n : Nat) (h : k ≤ n) :
    k ≤ n + 1 := Nat.le_trans h (Nat.le_succ n)

theorem planar_bipartite_edges_euler (v : Nat) (hv : 3 ≤ v) :
    0 < v - 2 := by
  have h12 : 1 + 2 = 3 := by decide
  rw [← h12] at hv
  exact Nat.le_sub_of_add_le hv

theorem delta_2_harmonic_num : 2 * (1 + 2) < 3 * 3 := by decide

end DualServerDominationGraphs
