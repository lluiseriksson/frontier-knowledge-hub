namespace EulerGenusCurvatureThreshold

theorem euler_simple_bound_slack (e n g : Int) (h : e <= 3 * n - 6 + 3 * g) :
    0 <= 3 * n - 6 + 3 * g - e :=
  Int.sub_nonneg_of_le h

theorem euler_bipartite_bound_slack (e n g : Int) (h : e <= 2 * n - 4 + 2 * g) :
    0 <= 2 * n - 4 + 2 * g - e :=
  Int.sub_nonneg_of_le h

theorem bipartite_tighter_than_simple (n g : Int) (hn : 2 <= n) (hg : 0 <= g) :
    2 * (n - 2) + 2 * g <= 3 * (n - 2) + 3 * g := by
  have hn2 : 0 <= n - 2 := Int.sub_nonneg_of_le hn
  have h1 : 2 * (n - 2) <= 3 * (n - 2) :=
    Int.mul_le_mul_of_nonneg_right (Int.le.intro 1 rfl : (2 : Int) <= 3) hn2
  have h2 : 2 * g <= 3 * g :=
    Int.mul_le_mul_of_nonneg_right (Int.le.intro 1 rfl : (2 : Int) <= 3) hg
  exact Int.add_le_add h1 h2

theorem apex_bipartite_bound (e p q g : Int) (h : e <= p + 2 * q + 2 * g) :
    0 <= p + 2 * q + 2 * g - e :=
  Int.sub_nonneg_of_le h

theorem curvature_threshold_scaled (k eta : Int) (h : eta - 1 <= 3 * k) :
    0 <= 3 * k - (eta - 1) :=
  Int.sub_nonneg_of_le h

theorem curvature_nonneg_excess (eta : Int) (h1 : eta <= 1) :
    eta - 1 <= 0 := by
  rw [Int.sub_eq_add_neg]
  have h2 := Int.add_le_add_right h1 (-1)
  have hzero : (1 : Int) + -1 = 0 := rfl
  rw [hzero] at h2
  exact h2

theorem planar_floor_lower (eta F : Int) (h : eta * F <= 15) :
    0 <= 15 - eta * F :=
  Int.sub_nonneg_of_le h

theorem planar_floor_upper (eta F : Int) (h : 15 < eta * (F + 1)) :
    0 < eta * (F + 1) - 15 :=
  Int.sub_pos_of_lt h

theorem planar_threshold_gap_pos (eta F : Int) (h1 : eta * F <= 15) (h2 : 15 < eta * (F + 1)) :
    eta * F < eta * (F + 1) :=
  Int.lt_of_le_of_lt h1 h2

theorem genus_eight_monotone (g : Int) :
    8 * g <= 8 * (g + 1) := by
  have h1 : g <= g + 1 := Int.le_add_of_nonneg_right (Int.le.intro 1 rfl : (0 : Int) <= 1)
  exact Int.mul_le_mul_of_nonneg_left h1 (Int.le.intro 8 rfl)

theorem degree_floor_nonneg (g : Int) (hg : 0 <= g) :
    0 <= 8 * g :=
  Int.mul_nonneg (Int.le.intro 8 rfl) hg

theorem min_degree_three_lower (d : Nat) (h : 3 <= d) :
    1 <= d :=
  Nat.le_trans (Nat.le_trans (Nat.le_succ 1) (Nat.le_succ 2)) h

theorem laplacian_curvature_split (lx ly : Int) :
    lx - ly + ly = lx :=
  Int.sub_add_cancel lx ly

theorem apex_vertex_degree_slack (p q : Int) (hp : 0 <= p) (hq : 0 <= q) :
    0 <= p + 2 * q :=
  Int.add_nonneg hp (Int.mul_nonneg (Int.le.intro 2 rfl) hq)

theorem euler_char_planar_edges (n : Int) (h : 3 <= n) :
    3 <= 3 * n - 6 := by
  have hn : 9 <= 3 * n := Int.mul_le_mul_of_nonneg_left h (Int.le.intro 3 rfl)
  have hs : 9 - 6 <= 3 * n - 6 := Int.sub_le_sub_right hn 6
  exact hs

theorem bipartite_two_n_sub_four (n : Int) (h : 2 <= n) :
    0 <= 2 * n - 4 := by
  have hn : 4 <= 2 * n := Int.mul_le_mul_of_nonneg_left h (Int.le.intro 2 rfl)
  have hs : 4 - 4 <= 2 * n - 4 := Int.sub_le_sub_right hn 4
  exact hs

theorem planar_genus_zero_identity (n : Int) :
    3 * n - 6 + 3 * 0 = 3 * n - 6 := by
  rw [Int.mul_zero, Int.add_zero]

theorem planar_apex_identity (p q : Int) :
    p + 2 * q + 2 * 0 = p + 2 * q := by
  rw [Int.mul_zero, Int.add_zero]

theorem curvature_shift_monotone (k1 k2 d : Int) (h : k1 <= k2) :
    k1 + d <= k2 + d :=
  Int.add_le_add_right h d

theorem euler_genus_double_triple (g : Int) (hg : 0 <= g) :
    2 * g <= 3 * g :=
  Int.mul_le_mul_of_nonneg_right (Int.le.intro 1 rfl : (2 : Int) <= 3) hg

end EulerGenusCurvatureThreshold
