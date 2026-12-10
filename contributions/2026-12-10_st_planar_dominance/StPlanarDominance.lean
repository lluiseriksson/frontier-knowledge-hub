namespace StPlanarDominance

theorem dominance_transitive (xu xv xw yu yv yw : Int)
    (hx1 : xu <= xv) (hx2 : xv <= xw) (hy1 : yu <= yv) (hy2 : yv <= yw) :
    xu <= xw ∧ yu <= yw :=
  ⟨Int.le_trans hx1 hx2, Int.le_trans hy1 hy2⟩

theorem incomparable_cross_order (x1 x2 y1 y2 : Int)
    (hx : x1 < x2) (hy : y2 < y1) :
    0 < x2 - x1 ∧ 0 < y1 - y2 :=
  ⟨Int.sub_pos_of_lt hx, Int.sub_pos_of_lt hy⟩

theorem allowed_square_gap (x1 x2 : Int) (h : x1 + 1 <= x2) :
    4 * x1 + 1 < 4 * x2 := by
  have hm : 4 * x1 + 4 <= 4 * x2 := by
    have hmul := Int.mul_le_mul_of_nonneg_left h (Int.le.intro 4 rfl : (0 : Int) <= 4)
    rw [Int.mul_add, Int.mul_one] at hmul
    exact hmul
  have h14 : 4 * x1 + 1 < 4 * x1 + 4 :=
    Int.add_lt_add_left (Int.le.intro 2 rfl : (1 : Int) < 4) (4 * x1)
  exact Int.lt_of_lt_of_le h14 hm

theorem euler_planar_st_diamond : (4 : Int) - 5 + 3 = 2 := rfl

theorem max_planar_edges_four_vertices : (5 : Nat) <= 3 * 4 - 6 := Nat.le_add_right 5 1

theorem topological_order_antisymm (x1 x2 : Int)
    (h1 : x1 <= x2) (h2 : x2 <= x1) :
    x1 = x2 :=
  Int.le_antisymm h1 h2

theorem source_min_dominates_all (xs xu ys yu : Int)
    (hx : xs <= xu) (hy : ys <= yu) :
    xs + ys <= xu + yu :=
  Int.add_le_add hx hy

theorem sink_max_dominated_by_all (xu xt yu yt : Int)
    (hx : xu <= xt) (hy : yu <= yt) :
    0 <= (xt - xu) + (yt - yu) :=
  Int.add_nonneg (Int.sub_nonneg_of_le hx) (Int.sub_nonneg_of_le hy)

theorem edge_box_width_one (x : Int) :
    (4 * x + 1) - 4 * x = 1 := by
  rw [Int.add_comm, Int.add_sub_cancel]

theorem positive_weight_sum_pos (w1 w2 : Int) (h1 : 0 < w1) (h2 : 0 < w2) :
    0 < w1 + w2 :=
  Int.add_pos h1 h2

theorem subdivision_edge_increment (e : Nat) :
    e < e + 1 :=
  Nat.lt_succ_self e

theorem coordinate_shift_invariant (x1 x2 shift : Int) (h : x1 <= x2) :
    x1 + shift <= x2 + shift :=
  Int.add_le_add_right h shift

theorem dominance_cone_closed_scale (lam dx dy : Int)
    (hl : 0 <= lam) (hx : 0 <= dx) (hy : 0 <= dy) :
    0 <= lam * (dx + dy) :=
  Int.mul_nonneg hl (Int.add_nonneg hx hy)

theorem face_count_nonneg (e v f : Int) (h : v - e + f = 2) :
    f = 2 - v + e := by
  have h1 := congrArg (fun z => z - v + e) h
  have hl : v - e + f - v + e = f := by
    simp only [Int.sub_eq_add_neg]
    have g : v + -e + f + -v + e = f + ((v + -v) + (-e + e)) := by ac_rfl
    rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]
  rw [hl] at h1
  exact h1

theorem collinear_segment_slope (dx dy : Int) (hx : 0 < dx) (hy : 0 < dy) :
    0 < dx * dy :=
  Int.mul_pos hx hy

theorem vertex_order_pair_symm (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem grid_size_quadratic_bound (n : Nat) (hn : 2 <= n) :
    4 <= n * n :=
  Nat.mul_le_mul hn hn

theorem planar_dual_vertex_min (f : Nat) (hf : 2 <= f) :
    0 < f :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 1) hf

theorem path_length_monotone (p1 p2 : Nat) (h : p1 <= p2) :
    p1 <= p2 + 1 :=
  Nat.le_trans h (Nat.le_succ p2)

theorem st_distinct_endpoints : (0 : Nat) < 3 := Nat.zero_lt_succ 2

end StPlanarDominance
