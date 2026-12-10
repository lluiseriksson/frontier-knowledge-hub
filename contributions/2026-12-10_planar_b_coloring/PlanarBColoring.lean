namespace PlanarBColoring

theorem palette_forbidden_available_sum (d_max d_x s_x : Int) :
    (2 * d_x - 2 + s_x) + (2 * (d_max - d_x) + 6 - s_x) = 2 * d_max + 4 := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have g : 2 * d_x + -2 + s_x + (2 * d_max + -(2 * d_x) + 6 + -s_x) =
      2 * d_max + (-2 + 6) + ((2 * d_x + -(2 * d_x)) + (s_x + -s_x)) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]
  rfl

theorem planar_bound_d_ge_five (d : Nat) (h : 5 <= d) :
    14 <= 2 * d + 4 := by
  have hm := Nat.mul_le_mul_left 2 h
  exact Nat.add_le_add_right hm 4

theorem available_palette_margin_pos (d_max d_x s_x : Int)
    (hd : d_x < d_max) (hs : s_x <= 3) :
    0 < 2 * (d_max - d_x) + 6 - s_x := by
  have h1 : 1 <= d_max - d_x := Int.sub_pos_of_lt hd
  have h2 : 2 <= 2 * (d_max - d_x) := by
    have hm := Int.mul_le_mul_of_nonneg_left h1 (Int.le.intro 2 rfl : (0 : Int) <= 2)
    rw [Int.mul_one] at hm
    exact hm
  have hs6 : 3 <= 6 + -s_x := by
    have hsub := Int.sub_le_sub_left hs 6
    rw [show (6 : Int) - 3 = 3 by rfl, Int.sub_eq_add_neg] at hsub
    exact hsub
  have hsum : 5 <= 2 * (d_max - d_x) + (6 + -s_x) := Int.add_le_add h2 hs6
  rw [Int.sub_eq_add_neg, Int.add_assoc]
  exact Int.lt_of_lt_of_le (Int.le.intro 4 rfl : (0 : Int) < 5) hsum

theorem subgraph_edge_excess_nonneg (eq_cnt m_de : Int) (h : 2 <= eq_cnt - m_de) :
    0 <= eq_cnt - m_de :=
  Int.le_trans (Int.le.intro 2 rfl) h

theorem two_t_edge_bound (t k eq_cnt m_de : Int) (h : 2 * t <= k - eq_cnt + m_de) :
    0 <= k - eq_cnt + m_de - 2 * t :=
  Int.sub_nonneg_of_le h

theorem three_t_discharge_bound (t k m_de n3 n4 : Int)
    (h : 3 * t <= k + m_de + 3 * n3 + 4 * n4) :
    0 <= k + m_de + 3 * n3 + 4 * n4 - 3 * t :=
  Int.sub_nonneg_of_le h

theorem handshaking_subgraph_double (q_edges : Nat) :
    2 * q_edges = q_edges + q_edges :=
  Nat.two_mul q_edges

theorem chromatic_number_le_b_chromatic (chi qb : Int) (h : chi <= qb) :
    0 <= qb - chi :=
  Int.sub_nonneg_of_le h

theorem neighbor_degree_deficit_split (e_in e_cr dq : Int) :
    e_in + e_cr - dq = (e_in - dq) + e_cr := by
  simp only [Int.sub_eq_add_neg]
  ac_rfl

theorem sdr_hall_condition_card (avail deg : Nat) (h : deg <= avail) :
    0 <= avail - deg := by
  have _h := h
  exact Nat.zero_le (avail - deg)

theorem delta_plus_one_greedy_bound (delta : Nat) :
    delta + 1 <= 2 * delta + 4 := by
  have h1 : delta <= 2 * delta := by
    rw [Nat.two_mul delta]
    exact Nat.le_add_right delta delta
  exact Nat.add_le_add h1 (Nat.le_add_right 1 3)

theorem planar_avg_degree_lt_six (e v : Int) (h : e <= 3 * v - 6) (hv : 3 <= v) :
    e <= 3 * v := by
  have _hv := hv
  have hs : 3 * v - 6 <= 3 * v := by
    rw [Int.sub_eq_add_neg]
    have hl := Int.add_le_add_left (Int.le.intro 6 rfl : (-6 : Int) <= 0) (3 * v)
    rw [Int.add_zero] at hl
    exact hl
  exact Int.le_trans h hs

theorem color_class_dominating_size (n c : Nat) (h : c <= n) :
    c <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem planar_euler_min_degree_five (n : Nat) : 0 < 5 + n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 4) (Nat.le_add_right 5 n)

theorem b_coloring_extension_step (k : Nat) : k < k + 1 := Nat.lt_succ_self k

theorem induced_sub_degree_sum (s1 s2 : Int) :
    s1 + s2 = s2 + s1 :=
  Int.add_comm s1 s2

theorem forbidden_set_nonneg (f : Int) (hf : 0 <= f) :
    0 <= f + 0 := by
  rw [Int.add_zero]
  exact hf

theorem max_degree_delta_pos (d : Nat) (hd : 1 <= d) :
    0 < d :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hd

theorem color_count_parity (d : Nat) :
    2 * d + 4 = 2 * (d + 2) := by
  rw [Nat.mul_add]

theorem q_deficit_telescoping (a b c : Int) :
    (a - b) + (b - c) = a - c := by
  simp only [Int.sub_eq_add_neg]
  have g : a + -b + (b + -c) = a + -c + (-b + b) := by ac_rfl
  rw [g, Int.add_left_neg, Int.add_zero]

end PlanarBColoring
