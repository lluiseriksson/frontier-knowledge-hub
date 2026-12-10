namespace BipartiteStrongEdge

theorem clique_packing_coeff_diff (r R : Int) :
    (r + 1) * (2 * R + 1) - (R + 1) * (2 * r + 1) = R - r := by
  have hL : (r + 1) * (2 * R + 1) - (R + 1) * (2 * r + 1) =
      (2 * r * R + r + 2 * R + 1) - (2 * R * r + R + 2 * r + 1) := by
    simp only [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
    have e1 : r * (2 * R) = 2 * r * R := by ac_rfl
    have e2 : R * (2 * r) = 2 * R * r := by ac_rfl
    rw [e1, e2]
    ac_rfl
  rw [hL]
  have e3 : 2 * R * r = 2 * r * R := by ac_rfl
  rw [e3, Int.sub_eq_add_neg, Int.neg_add, Int.neg_add, Int.neg_add]
  have e4 : ((2 * r * R + r + 2 * R + 1) + (-(2 * r * R) + -R + -(2 * r) + -1)) =
      (R + -r) + (2 * r * R + -(2 * r * R)) + (1 + -1) + (r + -r) + (R + -R) := by
    rw [Int.two_mul r, Int.two_mul R]
    simp only [Int.neg_add]
    ac_rfl
  rw [e4, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg]
  rw [Int.add_zero, Int.add_zero, Int.add_zero, Int.add_zero, ← Int.sub_eq_add_neg]

theorem clique_packing_coeff_monotone (r R : Int) (h : r <= R) :
    (R + 1) * (2 * r + 1) <= (r + 1) * (2 * R + 1) := by
  have hsub := Int.sub_nonneg_of_le h
  rw [← clique_packing_coeff_diff r R] at hsub
  have ht := Int.add_le_add_right hsub ((R + 1) * (2 * r + 1))
  rw [Int.zero_add, Int.sub_add_cancel] at ht
  exact ht

theorem slack_poly_nonneg (k c u1 u2 : Int)
    (hk : 2 <= k) (hc : 0 <= c) (hu1 : 0 <= u1) (hu2 : 0 <= u2) :
    0 <= (k - 1) * (k - 2) * c * c + 2 * (k - 2) * c * (u1 + u2) + 2 * (u1 * u2) := by
  have hk2 : 0 <= k - 2 := Int.sub_nonneg_of_le hk
  have hk1 : 0 <= k - 1 := Int.sub_nonneg_of_le (Int.le_trans (Int.le.intro 1 rfl) hk)
  have t1 : 0 <= (k - 1) * (k - 2) * c * c :=
    Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hk1 hk2) hc) hc
  have h02 : (0 : Int) <= 2 := Int.le.intro 2 rfl
  have t2 : 0 <= 2 * (k - 2) * c * (u1 + u2) :=
    Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg h02 hk2) hc) (Int.add_nonneg hu1 hu2)
  have t3 : 0 <= 2 * (u1 * u2) :=
    Int.mul_nonneg h02 (Int.mul_nonneg hu1 hu2)
  exact Int.add_nonneg (Int.add_nonneg t1 t2) t3

theorem density_fraction_clearing (r : Int) :
    (2 * r + 1) + 1 = 2 * (r + 1) := by
  rw [Int.mul_add, Int.mul_one, Int.add_assoc]
  rw [show (1 : Int) + 1 = 2 from rfl]

theorem high_density_ab_bound (n a b : Int) (h : n <= a * b) :
    0 <= a * b - n :=
  Int.sub_nonneg_of_le h

theorem biregular_edge_count_identity (a b n m edges : Int)
    (ha : edges = m * b) (hb : edges = n * a) :
    m * b = n * a := by
  rw [← ha, ← hb]

theorem degree_complement_nonneg (m b : Int) (h : b <= m) :
    0 <= m - b :=
  Int.sub_nonneg_of_le h

theorem radius_max_ge_left (m x y : Int)
    (hm : (m = x ∧ y <= x) ∨ (m = y ∧ x <= y)) :
    x <= m := by
  match hm with
  | Or.inl h => rw [h.1]; exact Int.le_refl x
  | Or.inr h => rw [h.1]; exact h.2

theorem radius_max_ge_right (m x y : Int)
    (hm : (m = x ∧ y <= x) ∨ (m = y ∧ x <= y)) :
    y <= m := by
  match hm with
  | Or.inl h => rw [h.1]; exact h.2
  | Or.inr h => rw [h.1]; exact Int.le_refl y

theorem pairing_certificate_monotone (n nu1 nu2 : Int) (h : nu1 <= nu2) :
    n - nu2 <= n - nu1 := by
  have hn : -nu2 <= -nu1 := Int.neg_le_neg h
  have ht := Int.add_le_add_left hn n
  simpa only [Int.sub_eq_add_neg] using ht

theorem ceil_matching_div_bound (ej dj m : Int)
    (hd : 0 <= dj + 1) (hm : ej <= m * (dj + 1)) :
    0 <= m * (dj + 1) - ej := by
  have _guard := hd
  exact Int.sub_nonneg_of_le hm

theorem component_decomposition_two (u s1 s2 cross : Int) :
    u + (s1 + s2) + cross = u + s1 + s2 + cross := by
  ac_rfl

theorem cross_edge_budget_nonneg (p1 q2 p2 q1 nu : Int)
    (h : nu <= p1 * q2 + p2 * q1) :
    0 <= p1 * q2 + p2 * q1 - nu :=
  Int.sub_nonneg_of_le h

theorem clique_partition_denom_pos (r : Int) (hr : 0 <= r) :
    0 < 2 * r + 1 := by
  have h2r : 0 <= 2 * r := Int.mul_nonneg (Int.le.intro 2 rfl) hr
  have h1 : (0 : Int) < 1 := Int.le.intro 0 rfl
  exact Int.lt_of_lt_of_le h1 (by have t := Int.add_le_add_right h2r 1; rw [Int.zero_add] at t; exact t)

theorem packing_parts_upper (m d : Int) (hm : 0 <= m) (hd : 0 <= d) :
    m * (d + 1) <= m * (2 * d + 1) := by
  have hle : d + 1 <= 2 * d + 1 := by
    have t := Int.add_le_add_right hd (d + 1)
    rw [Int.zero_add] at t
    have e : d + (d + 1) = 2 * d + 1 := by
      rw [Int.two_mul]
      ac_rfl
    rw [← e]
    exact t
  exact Int.mul_le_mul_of_nonneg_left hle hm

theorem trim_threshold_ge_c (m c rhs : Int)
    (hm : (m = c ∧ rhs <= c) ∨ (m = rhs ∧ c <= rhs)) :
    c <= m :=
  radius_max_ge_left m c rhs hm

theorem trivial_matching_lower_bound (ej : Int) (h : 1 <= ej) :
    0 < ej :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) h

theorem two_component_symmetry (p1 q2 p2 q1 : Int) :
    p1 * q2 + p2 * q1 = p2 * q1 + p1 * q2 :=
  Int.add_comm (p1 * q2) (p2 * q1)

theorem half_density_threshold (n ab : Int) (h : ab < 2 * n) :
    0 < 2 * n - ab :=
  Int.sub_pos_of_lt h

theorem bipartite_empty_graph_scx : (0 : Int) * 0 = 0 := rfl

end BipartiteStrongEdge
