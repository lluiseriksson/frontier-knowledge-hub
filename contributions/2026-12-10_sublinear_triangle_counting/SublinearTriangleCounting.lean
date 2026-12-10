namespace SublinearTriangleCounting

theorem incidence_sum_triple (t : Nat) :
    t + t + t = 3 * t := by
  have h1 : 3 * t = (2 + 1) * t := rfl
  rw [h1, Nat.add_mul, Nat.one_mul, Nat.two_mul, Nat.add_assoc]

theorem triangle_partition_sum (t1 t2 t : Nat) (h : t1 + t2 = t) :
    t - t1 = t2 := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem closed_wedge_count_le_total (c w : Nat) (h : c <= w) :
    0 <= w - c := by
  have _h := h
  exact Nat.zero_le (w - c)

theorem degree_threshold_split_mono (t1 t : Nat) (h : t1 <= t) :
    t1 <= t + 1 :=
  Nat.le_trans h (Nat.le_succ t)

theorem wedge_indicator_zero_or_one (x : Nat) (hx : x <= 1) :
    x * x <= 1 := by
  have h1 := Nat.mul_le_mul hx hx
  rw [Nat.mul_one] at h1
  exact h1

theorem sublinear_heavy_degree_bound (d n : Nat) (h : d < n) :
    d + 1 <= n :=
  h

theorem arboricity_triangle_edge_double (m : Nat) :
    m + m = 2 * m := by
  rw [Nat.two_mul]

theorem closed_wedge_unbiased_factor : (15 : Nat) = 3 * 5 := rfl

theorem sample_complexity_positive (m : Nat) : 0 < m + 1 := Nat.zero_lt_succ m

theorem vertex_triangle_count_comm (ta tb : Nat) :
    ta + tb = tb + ta :=
  Nat.add_comm ta tb

theorem incidence_partition_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem zero_triangle_empty_graph : (3 : Nat) * 0 = 0 := rfl

theorem estimator_slack_nonneg (a b : Int) (h : a <= b) :
    0 <= b - a :=
  Int.sub_nonneg_of_le h

theorem edge_triangle_upper_bound (te m : Nat) (_h : te <= m) :
    m - te <= m :=
  Nat.sub_le m te

theorem k4_edge_triangle_exact : (4 : Nat) * 3 = 12 := rfl

theorem delta_max_degree_bound (d n : Nat) (h : d <= n) :
    0 <= n - d := by
  have _h := h
  exact Nat.zero_le (n - d)

theorem failure_prob_delta_pos (n : Nat) (hn : 1 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hn

theorem variance_wedge_nonneg (c w : Int) (hc : 0 <= c) (hw : 0 <= w) :
    0 <= c * w :=
  Int.mul_nonneg hc hw

theorem graph_edge_count_monotone (m1 m2 : Nat) (h : m1 <= m2) :
    m1 + 0 <= m2 := by
  rw [Nat.add_zero]
  exact h

theorem triangle_degree_handshaking (s t : Nat) (h : s = 3 * t) :
    s <= 3 * t :=
  Nat.le_of_eq h

end SublinearTriangleCounting
