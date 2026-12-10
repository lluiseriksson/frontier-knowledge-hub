namespace OllivierRicciPolyGrowth

theorem one_lipschitz_outward_closure (fu fv : Int) (iu iv : Int)
    (hf : fv = fu + 1) (hiu : iu = 1) (hiv : iv = 1) :
    (fv - iv) - (fu - iu) = 1 := by
  rw [hf, hiu, hiv]
  simp only [Int.sub_eq_add_neg]
  have g : fu + 1 + -1 + -(fu + -1) = 1 + ((fu + -fu) + (-1 + 1)) := by
    simp only [Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]

theorem outward_zero_step_lipschitz (fu fv : Int) (hf : fv = fu + 1) :
    (fv - 0) - (fu - 0) = 1 := by
  rw [hf, Int.sub_zero, Int.sub_zero, Int.add_comm, Int.add_sub_cancel]

theorem outward_boundary_step_lipschitz (fu fv : Int) (hf : fv = fu + 1) :
    (fv - 1) - (fu - 0) = 0 := by
  rw [hf, Int.sub_zero, Int.add_sub_cancel, Int.sub_self]

theorem nonneg_curvature_comparison (dhx dhy : Int) (h : dhy <= dhx) :
    0 <= dhx - dhy :=
  Int.sub_nonneg_of_le h

theorem poly_growth_linear_d2 (r : Nat) :
    2 * r + 1 <= 3 * (1 + 4 * (3 * r)) := by
  have h1 : 2 * r <= 36 * r := Nat.mul_le_mul_right r (Nat.le_add_right 2 34)
  have h36 : 3 * (1 + 4 * (3 * r)) = 36 * r + 3 := by
    rw [Nat.mul_add, Nat.mul_one, <- Nat.mul_assoc, <- Nat.mul_assoc, Nat.add_comm]
  rw [h36]
  exact Nat.add_le_add h1 (Nat.le_add_right 1 2)

theorem degree_at_least_two (d : Nat) (hd : 2 <= d) :
    1 < d :=
  Nat.lt_of_lt_of_le (Nat.lt_succ_self 1) hd

theorem radius_positive (r : Nat) (hr : 1 <= r) :
    0 < r :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hr

theorem two_pow_d_positive (d : Nat) :
    0 < 2 ^ d :=
  Nat.one_le_pow d 2 (Nat.zero_lt_succ 1)

theorem ball_growth_monotone (r1 r2 : Nat) (h : r1 <= r2) :
    3 * r1 <= 3 * r2 :=
  Nat.mul_le_mul_left 3 h

theorem cycle_six_kappa_zero : (0 : Int) + 1 - (1 + 1) = -1 := rfl

theorem potential_gradient_step (hy hx : Int) (h : hy - hx = 1) :
    hy = 1 + hx := by
  rw [<- h, Int.sub_add_cancel]

theorem laplacian_mean_difference (n1 n2 h0 : Int) :
    (n1 + n2) - 2 * h0 = (n1 - h0) + (n2 - h0) := by
  simp only [Int.sub_eq_add_neg]
  rw [Int.two_mul h0, Int.neg_add]
  ac_rfl

theorem tree_depth_child_step (f : Nat) : f < f + 1 := Nat.lt_succ_self f

theorem prefix_set_cardinality_le (a v : Nat) (h : a <= v) :
    a <= v + 1 :=
  Nat.le_trans h (Nat.le_succ v)

theorem ball_contains_origin (b : Nat) (hb : 1 <= b) :
    0 < b :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hb

theorem bipartite_degree_bound (md bd : Nat) (h : md <= bd) :
    md + 1 <= bd + 1 :=
  Nat.succ_le_succ h

theorem indicator_zero_or_one (i : Int) (h0 : 0 <= i) (h1 : i <= 1) :
    0 <= i * (1 - i) :=
  Int.mul_nonneg h0 (Int.sub_nonneg_of_le h1)

theorem wasserstein_nonneg (w : Int) (hw : 0 <= w) :
    0 <= w + 0 := by
  rw [Int.add_zero]
  exact hw

theorem curvature_lower_trans (k1 k2 d : Int) (h1 : k1 <= k2) (h2 : k2 <= d) :
    k1 <= d :=
  Int.le_trans h1 h2

theorem connected_graph_edges_pos (e : Nat) (he : 1 <= e) :
    0 < e :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) he

end OllivierRicciPolyGrowth
