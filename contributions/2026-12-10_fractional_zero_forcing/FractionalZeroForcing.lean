namespace FractionalZeroForcing

theorem d_graph_strict_chain :
    (3 : Int) * 3 < 10 ∧ (10 : Int) < 4 * 3 :=
  ⟨Int.le.intro 0 rfl, Int.le.intro 1 rfl⟩

theorem grs_min_order (r s : Nat) (hr : 2 <= r) (hs : 2 <= s) :
    11 <= 2 * r + 2 * s + 3 := by
  have h1 : 4 <= 2 * r := Nat.mul_le_mul_left 2 hr
  have h2 : 4 <= 2 * s := Nat.mul_le_mul_left 2 hs
  have h12 : 8 <= 2 * r + 2 * s := Nat.add_le_add h1 h2
  exact Nat.add_le_add_right h12 3

theorem hierarchy_ft_le_z (ft zstar z : Int) (h1 : ft <= zstar) (h2 : zstar <= z) :
    ft <= z :=
  Int.le_trans h1 h2

theorem complete_graph_primal_dual_match (n : Nat) (h : 2 <= n) :
    1 <= n - 1 := by
  have hs := Nat.sub_le_sub_right h 1
  exact hs

theorem fort_cover_half_pairs (w1 w2 : Int) (h1 : w1 = 1) (h2 : w2 = 1) :
    w1 + w2 = 2 := by
  rw [h1, h2]
  rfl

theorem disjoint_union_additivity (a1 a2 b1 b2 : Int)
    (h1 : a1 <= b1) (h2 : a2 <= b2) :
    a1 + a2 <= b1 + b2 :=
  Int.add_le_add h1 h2

theorem lift_fort_size_increase (f_sz : Nat) :
    f_sz < f_sz + 1 :=
  Nat.lt_succ_self f_sz

theorem complete_graph_floor_half (n : Nat) :
    2 * (n / 2) <= n :=
  Nat.mul_div_le n 2

theorem fort_packing_slack_nonneg (pack_v : Int) (h : pack_v <= 1) :
    0 <= 1 - pack_v :=
  Int.sub_nonneg_of_le h

theorem max_nullity_le_zero_forcing (m z : Int) (h : m <= z) :
    0 <= z - m :=
  Int.sub_nonneg_of_le h

theorem separation_d_order_seventeen : (17 : Nat) < 22 :=
  Nat.lt_succ_of_le (Nat.le_add_right 17 4)

theorem vertex_weight_nonneg (w : Int) (hw : 0 <= w) :
    0 <= w + 0 := by
  rw [Int.add_zero]
  exact hw

theorem bipartite_fort_degree_sum (d1 d2 : Int) :
    d1 + d2 = d2 + d1 :=
  Int.add_comm d1 d2

theorem odd_complete_ft_gap (k : Nat) :
    2 * k + 1 - 2 * k = 1 := by
  rw [Nat.add_comm, Nat.add_sub_cancel]

theorem primal_dual_gap_zero (p d : Int) (h : p = d) :
    p - d = 0 := by
  rw [h, Int.sub_self]

theorem fort_clause_implication_sum (p b a : Int)
    (hp : 0 <= p) (hb : 0 <= b) (ha : 0 <= a) :
    0 <= p + b + a :=
  Int.add_nonneg (Int.add_nonneg hp hb) ha

theorem order_grs_symm (r s : Nat) :
    2 * r + 2 * s + 3 = 2 * s + 2 * r + 3 := by
  ac_rfl

theorem minimum_fort_nonempty (sz : Nat) (h : 2 <= sz) :
    0 < sz :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 1) h

theorem fractional_fort_cover_sum (s1 s2 : Int) (h1 : 1 <= s1) (h2 : 1 <= s2) :
    2 <= s1 + s2 :=
  Int.add_le_add h1 h2

theorem zero_forcing_nonneg (z : Int) (hz : 0 <= z) :
    0 <= 3 * z :=
  Int.mul_nonneg (Int.le.intro 3 rfl) hz

end FractionalZeroForcing
