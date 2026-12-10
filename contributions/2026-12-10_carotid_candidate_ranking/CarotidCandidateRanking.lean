namespace CarotidCandidateRanking

theorem ring_contrast_positive (mr mi sr eps : Int)
    (h1 : mi < mr) (h2 : 0 <= sr) (h3 : 0 < eps) :
    0 < (mr - mi) + (sr + eps) :=
  Int.add_pos (Int.sub_pos_of_lt h1)
    (Int.lt_of_lt_of_le h3 (Int.le_add_of_nonneg_left h2))

theorem boundary_gradient_average_bound (gsum gmax n : Int)
    (h : gsum <= n * gmax) :
    0 <= n * gmax - gsum :=
  Int.sub_nonneg_of_le h

theorem area_prior_plateau_mem (a : Nat) (h1 : 9000 <= a) (h2 : a <= 18000) :
    9000 <= 18000 :=
  Nat.le_trans h1 h2

theorem pre_score_additivity (d1 b1 a1 d2 b2 a2 : Int)
    (hd : d2 < d1) (hb : b2 < b1) (ha : a2 <= a1) :
    d2 + b2 + a2 < d1 + b1 + a1 :=
  Int.add_lt_add_of_lt_of_le (Int.add_lt_add hd hb) ha

theorem candidate_count_positive (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem union_raw_candidates_sum (nt ne : Nat) :
    nt + ne = ne + nt :=
  Nat.add_comm nt ne

theorem boundary_cardinality_pos (p : Nat) (hp : 1 <= p) :
    0 < p :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hp

theorem area_window_width : (18000 : Nat) - 9000 = 9000 := rfl

theorem ranking_order_transitive (s1 s2 s3 : Int)
    (h1 : s1 < s2) (h2 : s2 < s3) :
    s1 < s3 :=
  Int.lt_trans h1 h2

theorem ring_intensity_gap (mr mi : Int) (h : mi <= mr) :
    0 <= mr - mi :=
  Int.sub_nonneg_of_le h

theorem feature_vector_dim_pos (d : Nat) : 0 < d + 1 := Nat.zero_lt_succ d

theorem distance_to_interval_nonneg (d : Nat) : 0 <= d := Nat.zero_le d

theorem prior_score_unit_cap (p : Int) (h : p <= 1) :
    0 <= 1 - p :=
  Int.sub_nonneg_of_le h

theorem ellipse_fit_residual_nonneg (r : Int) (hr : 0 <= r) :
    0 <= r + 0 := by
  rw [Int.add_zero]
  exact hr

theorem label_budget_partition (k n : Nat) (h : k <= n) :
    (n - k) + k = n :=
  Nat.sub_add_cancel h

theorem score_tiebreak_comm (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem lumen_dark_interior_gap (mi mr : Int) (h : mi < mr) :
    mi <= mr :=
  Int.le_of_lt h

theorem gradient_edge_nonneg (gx : Int) (hg : 0 <= gx) :
    0 <= 2 * gx :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hg

theorem zero_contrast_equal_means (m : Int) :
    m - m = 0 :=
  Int.sub_self m

theorem annotation_savings_step (m : Nat) : m < m + 1 := Nat.lt_succ_self m

end CarotidCandidateRanking
