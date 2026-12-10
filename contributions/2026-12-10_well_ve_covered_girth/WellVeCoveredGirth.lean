namespace WellVeCoveredGirth

theorem efficient_dom_degree_sum_eq (k s1 s2 v : Int)
    (h1 : k + s1 = v) (h2 : k + s2 = v) :
    s1 = s2 := by
  apply Int.add_left_cancel (a := k)
  rw [h1, h2]

theorem degree_symm_diff_cancel (sCommon sA sB : Int)
    (h : sCommon + sA = sCommon + sB) :
    sA = sB :=
  Int.add_left_cancel h

theorem tree_ball_euler_edges (v e : Int) (h : e + 1 = v) :
    v - e = 1 := by
  rw [← h, Int.add_comm e 1, Int.add_sub_cancel]

theorem layer_growth_min_deg_two (n1 n2 : Int) (h : 2 * n1 <= n2) (hn1 : 0 <= n1) :
    n1 <= n2 := by
  have hm := Int.mul_le_mul_of_nonneg_right (Int.le.intro 1 rfl : (1 : Int) <= 2) hn1
  rw [Int.one_mul] at hm
  exact Int.le_trans hm h

theorem girth_eight_blocks_b3_cycle : (2 : Nat) * 3 + 1 < 8 := Nat.lt_succ_self 7

theorem girth_upper_bound_nine (g : Int) (hg : g <= 9) :
    0 <= 9 - g :=
  Int.sub_nonneg_of_le hg

theorem b3_binary_tree_card : (1 : Nat) + 2 + 4 + 8 = 15 := rfl

theorem b3_binary_tree_edges : (15 : Nat) - 1 = 14 := rfl

theorem isolated_free_min_deg_ge_one (d : Int) (h : 2 <= d) :
    1 <= d :=
  Int.le_trans (Int.le.intro 1 rfl) h

theorem ve_domination_subset_bound (gVe gDom : Int) (h : gVe <= gDom) :
    0 <= gDom - gVe :=
  Int.sub_nonneg_of_le h

theorem well_covered_equal_cardinality (a b : Int) (h : a = b) :
    a - b = 0 := by
  rw [h, Int.sub_self]

theorem closed_neighborhood_partition (n1 n2 v : Int)
    (h1 : 0 <= n1) (h2 : n1 + n2 = v) :
    n2 <= v := by
  have hle : n2 <= n1 + n2 := by
    have ht := Int.add_le_add_right h1 n2
    rw [Int.zero_add] at ht
    exact ht
  rw [← h2]
  exact hle

theorem independent_set_l4_complement (p l4 : Int) (h : p <= l4) :
    0 <= l4 - p :=
  Int.sub_nonneg_of_le h

theorem vertex_edge_incidence_deg (dSum nEdges : Int) (h : dSum = 2 * nEdges) :
    dSum - 2 * nEdges = 0 := by
  rw [h, Int.sub_self]

theorem distance_triangle_girth (d1 d2 cLen : Int)
    (h : cLen <= d1 + d2 + 1) :
    0 <= d1 + d2 + 1 - cLen :=
  Int.sub_nonneg_of_le h

theorem efficient_c9_coverage : (3 : Nat) * (1 + 2) = 9 := rfl

theorem ve_bridge_neighbor_exists (d : Int) (h : 1 <= d) :
    0 < d :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) h

theorem shortest_cycle_nonneg_excess (g : Int) (h : 8 <= g) :
    0 <= g - 8 :=
  Int.sub_nonneg_of_le h

theorem leaf_free_min_deg_two (d : Int) (h : 2 <= d) :
    0 < d :=
  Int.lt_of_lt_of_le (Int.le.intro 1 rfl) h

theorem single_edge_two_ends : (1 : Nat) + 1 = 2 := rfl

end WellVeCoveredGirth
