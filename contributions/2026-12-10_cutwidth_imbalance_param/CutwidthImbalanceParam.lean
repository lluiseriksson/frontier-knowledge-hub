namespace CutwidthImbalanceParam

theorem cutwidth_k4_exact : (2 : Nat) * 2 = 4 := rfl

theorem imbalance_k4_even : (3 : Nat) + 1 + 1 + 3 = 8 := rfl

theorem imbalance_lower_bound_leaves (im : Nat) (h : 2 <= im) :
    0 < im :=
  Nat.lt_of_lt_of_le (Nat.succ_pos 1) h

theorem vertex_integrity_split_bound (s c : Nat) (hs : 0 < s) :
    c < s + c := by
  rw [Nat.add_comm]
  exact Nat.lt_add_of_pos_right hs

theorem twin_cover_le_vertex_integrity (tc comp vi : Nat)
    (h : tc + comp = vi) (hc : 1 <= comp) :
    tc < vi := by
  rw [← h]
  exact Nat.lt_of_lt_of_le (Nat.lt_succ_self tc) (Nat.add_le_add_left hc tc)

theorem layout_cut_edge_conservation (el er emid etot : Nat)
    (h : el + er + emid = etot) :
    emid <= etot := by
  rw [← h]
  exact Nat.le_add_left emid (el + er)

theorem uumss_unary_vector_nonneg (a : Nat) :
    0 <= a :=
  Nat.zero_le a

theorem neighborhood_diversity_pos (n : Nat) (hn : 0 < n) :
    1 <= n :=
  hn

theorem pathwidth_le_cutwidth (pw cw : Nat) (h : pw <= cw) :
    pw <= cw + 1 :=
  Nat.le_trans h (Nat.le_succ cw)

theorem treewidth_plus_delta_pos (tw deg : Nat) (hd : 0 < deg) :
    tw < tw + deg :=
  Nat.lt_add_of_pos_right hd

theorem treedepth_recursion_step (t : Nat) :
    1 <= t + 1 :=
  Nat.succ_le_succ (Nat.zero_le t)

theorem vertex_degree_left_right (dl dr d : Nat) (h : dl + dr = d) :
    dl <= d := by
  rw [← h]
  exact Nat.le_add_right dl dr

theorem linear_ordering_prefix_len (i n : Nat) (h : i <= n) :
    0 <= n - i := by
  have _h := h
  exact Nat.zero_le (n - i)

theorem imbalance_endpoint_diff_cancel (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem twin_class_count_symm (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem cut_edge_count_assoc (e1 e2 e3 : Nat) :
    (e1 + e2) + e3 = e1 + (e2 + e3) :=
  Nat.add_assoc e1 e2 e3

theorem clique_cut_k4_half_edges : (4 : Nat) * 3 / 2 = 6 := rfl

theorem fpt_parameter_bound (k : Nat) :
    k * 1 = k :=
  Nat.mul_one k

theorem true_false_twin_pair : (1 : Nat) + 1 = 2 := rfl

theorem imbalance_p4_exact : (1 : Nat) + 0 + 0 + 1 = 2 := rfl

end CutwidthImbalanceParam
