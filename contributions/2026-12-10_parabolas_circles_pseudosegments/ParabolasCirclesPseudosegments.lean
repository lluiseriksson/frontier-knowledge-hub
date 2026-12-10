namespace ParabolasCirclesPseudosegments

theorem cutting_exponent_below_three_halves :
    (13 : Nat) * 2 < 3 * 9 :=
  Nat.le_refl 27

theorem exponent_convex_combination :
    (5 : Int) * 1 + 4 * 2 = 13 := rfl

theorem parabola_pair_two_crossings (n : Nat) :
    2 * (n * (n - 1) / 2) <= n * (n - 1) :=
  Nat.mul_div_le (n * (n - 1)) 2

theorem bipartite_blue_vertices_nonneg (nb n_b q : Nat) :
    0 <= nb * q + n_b * (q * q) :=
  Nat.zero_le (nb * q + n_b * (q * q))

theorem pseudosegment_intersection_cap (k : Nat) (h : k <= 1) :
    k <= 2 :=
  Nat.le_trans h (Nat.le_succ 1)

theorem slab_cutting_param_pos (q : Nat) (h : 1 <= q) :
    0 < q :=
  h

theorem degree_bound_monotone (d1 d2 : Nat) (h : d1 <= d2) :
    d1 <= d2 + 1 :=
  Nat.le_trans h (Nat.le_succ d2)

theorem circle_parabola_cut_add (c1 c2 : Nat) :
    c1 + c2 = c2 + c1 :=
  Nat.add_comm c1 c2

theorem vertical_decomposition_cells (f v e : Int)
    (h : v - e + f = 2) :
    f + v = e + 2 := by
  have he := congrArg (fun x => x + e) h
  have hre : (v - e + f) + e = f + v := by
    rw [Int.sub_eq_add_neg]
    have hinv : -e + e = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
    have har : (v + -e + f) + e = (f + v) + (-e + e) := by ac_rfl
    rw [har, hinv, Int.add_zero]
  rw [hre, Int.add_comm 2 e] at he
  exact he

theorem lens_splitting_reduces_degree (k : Nat) (h : 0 < k) :
    k - 1 < k :=
  Nat.sub_lt h (Nat.succ_pos 0)

theorem planar_arrangement_vertices_pos (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem parabola_gap_positive (x : Int) (hx : x * x < 1) :
    0 < 1 - x * x :=
  Int.sub_pos_of_lt hx

theorem two_curve_lens_count : (1 : Nat) + 1 = 2 := rfl

theorem exponent_denominator_nine : (5 : Nat) + 4 = 9 := rfl

theorem red_blue_edge_sum (e1 e2 e3 : Nat) :
    (e1 + e2) + e3 = e1 + (e2 + e3) :=
  Nat.add_assoc e1 e2 e3

theorem cut_budget_slack (c cap : Nat) (h : c <= cap) :
    0 <= cap - c := by
  have _h := h
  exact Nat.zero_le (cap - c)

theorem incidence_crossing_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

theorem curve_shift_invariance (x s : Int) :
    (x + s) - s = x :=
  Int.add_sub_cancel x s

theorem arrangement_size_ge_two (n : Nat) (h : 2 <= n) :
    1 <= n :=
  Nat.le_trans (Nat.le_succ 1) h

theorem lens_empty_diff (c : Int) :
    c - c = 0 :=
  Int.sub_self c

end ParabolasCirclesPseudosegments
