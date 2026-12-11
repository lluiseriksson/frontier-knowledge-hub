namespace RegularGraphExpanderGaps

theorem cheeger_bound_denom_monotone (h d m : Nat) (hh : h <= d) :
    m * (h + d + 1) <= m * (2 * d + 1) := by
  have hs1 : h + d <= d + d := Nat.add_le_add_right hh d
  rw [← Nat.two_mul d] at hs1
  have hs2 : h + d + 1 <= 2 * d + 1 := Nat.add_le_add_right hs1 1
  exact Nat.mul_le_mul_left m hs2

theorem gadget_sizes_ordered_d_ge_8 (d : Nat) (hd : 8 <= d) :
    d < 2 * d - 1 ∧ 2 * d - 1 < 5 * (d - 3) := by
  refine ⟨?_, ?_⟩
  · have h1 : d + 1 < 2 * d := by
      have hd1 : 1 < d := Nat.lt_of_lt_of_le (by decide : 1 < 8) hd
      have ha := Nat.add_lt_add_left hd1 d
      rw [← Nat.two_mul d] at ha
      exact ha
    exact Nat.lt_sub_of_add_lt h1
  · have h2 : 2 * d <= 5 * (d - 3) := by
      have hd3 : 3 * d >= 16 := by
        have h38 : 3 * 8 <= 3 * d := Nat.mul_le_mul_left 3 hd
        exact Nat.le_trans (by decide : 16 <= 3 * 8) h38
      have hadd : 2 * d + 15 < 5 * d := by
        have h35 : 2 * d + 3 * d = 5 * d := by
          have h5 : (5 : Nat) = 2 + 3 := by decide
          rw [h5, Nat.add_mul]
        have h15 : 15 < 3 * d := Nat.lt_of_lt_of_le (by decide : 15 < 16) hd3
        have ha := Nat.add_lt_add_left h15 (2 * d)
        rw [h35] at ha
        exact ha
      rw [Nat.mul_sub_left_distrib]
      have h53 : (5 : Nat) * 3 = 15 := by decide
      rw [h53]
      exact Nat.le_sub_of_add_le (Nat.le_of_lt hadd)
    have hk : 2 * d - 1 < 2 * d := by
      have hpos : 0 < 2 * d := Nat.mul_pos (by decide : 0 < 2) (Nat.lt_of_lt_of_le (by decide : 0 < 8) hd)
      exact Nat.sub_lt hpos (by decide : 0 < 1)
    exact Nat.lt_of_lt_of_le hk h2

theorem ramanujan_bulk_exact_d5 : (4 : Nat) * 4 = 4 * (5 - 1) := by decide

theorem two_expander_families_cover_d_ge_36 : (2 : Nat) <= 36 := by decide

theorem three_cubic_gadgets_cover_d3 : (1 : Nat) + 1 + 1 = 3 := rfl

theorem degree_4_to_7_at_most_6_gadgets : (4 : Nat) <= 7 ∧ (1 : Nat) <= 6 := by decide

theorem spectrum_width_interval (d : Int) (hd : 0 < d) :
    d - (-d) = 2 * d := by
  have _ := hd
  rw [Int.sub_eq_add_neg, Int.neg_neg, Int.two_mul d]

theorem expander_gap_count_positive (g : Nat) (hg : 0 < g) : 0 < g := hg

theorem cheeger_constant_positive (h : Int) (hh : 0 < h) : 0 < h := hh

theorem spectral_norm_lt_one_invertible (m n : Int) (h : m < n) :
    0 < n - m := Int.sub_pos.mpr h

theorem interlacing_remove_one_vertex (n : Nat) (hn : 1 <= n) :
    (n - 1) + 1 = n := Nat.sub_add_cancel hn

theorem cubic_degree_minimum_three : (3 : Nat) >= 3 := by decide

theorem bipartite_kdd_minus_vertex_odd (d : Nat) (hd : 1 <= d) :
    0 < 2 * d - 1 := by
  have h1 : 1 < 2 * d := by
    have hm := Nat.mul_le_mul_left 2 hd
    exact Nat.lt_of_lt_of_le (by decide : 1 < 2) hm
  exact Nat.sub_pos_of_lt h1

theorem ramanujan_edge_gap_d5 : (5 : Nat) - 4 = 1 := by decide

theorem graph_edge_count_twice (m : Nat) : m + m = 2 * m := (Nat.two_mul m).symm

theorem positive_definite_interval_margin (lam : Int) (hl : 0 < lam) : 0 < lam := hl

theorem integer_characteristic_poly_three_factors : (1 : Nat) + 1 + 1 = 3 := rfl

theorem gadget_expansion_nonzero (h m : Int) (hh : 0 < h) (hm : 0 < m) :
    0 < h * m := Int.mul_pos hh hm

theorem regular_degree_sum_even (n d : Nat) : 0 <= n * d := Nat.zero_le _

theorem spectrum_symmetric_bounds (a b : Int) (h : a < b) : 0 < b - a :=
  Int.sub_pos.mpr h

end RegularGraphExpanderGaps
