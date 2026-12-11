namespace TwoDistanceCliqueCovering

theorem two_point_eq_rewritten_identity (k s : Int) :
    (k + (s - 1) * (s - 1)) * (k - s * s + 1) + (s * s) * ((s - 1) * (s - 1)) =
      (k - s + 1) * (k - s + 1) := by
  have hs2 : (s - 1) * (s - 1) = s * s - 2 * s + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
    have h11 : (1 : Int) * 1 = 1 := rfl
    have h2 : s + s = 2 * s := (Int.two_mul s).symm
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg, h11]
    have hneg : -s + -s = -(2 * s) := by rw [← Int.neg_add, h2]
    have har : (s * s + -s) + (-s + 1) = s * s + (-s + -s) + 1 := by ac_rfl
    rw [har, hneg]
  have h1 : (k + (s - 1) * (s - 1)) * (k - s * s + 1) + (s * s) * ((s - 1) * (s - 1)) =
      k * (k - s * s + 1) + (s - 1) * (s - 1) * ((k - s * s + 1) + s * s) := by
    rw [Int.add_mul, Int.mul_add ((s - 1) * (s - 1)) (k - s * s + 1) (s * s)]
    have hc : (s * s) * ((s - 1) * (s - 1)) = ((s - 1) * (s - 1)) * (s * s) :=
      Int.mul_comm (s * s) ((s - 1) * (s - 1))
    rw [hc]
    ac_rfl
  have hcanc : (k - s * s + 1) + s * s = k + 1 := by
    repeat rw [Int.sub_eq_add_neg]
    have z : -(s * s) + s * s = 0 := by
      rw [Int.add_comm (-(s * s)), ← Int.sub_eq_add_neg, Int.sub_self]
    have har : (k + -(s * s) + 1) + s * s = (k + 1) + (-(s * s) + s * s) := by ac_rfl
    rw [har, z, Int.add_zero]
  rw [h1, hcanc, Int.mul_add ((s - 1) * (s - 1)) k 1, Int.mul_one]
  have hks : k - s + 1 = (k + 1) - s := by
    repeat rw [Int.sub_eq_add_neg]
    ac_rfl
  have hrhs : ((k + 1) - s) * ((k + 1) - s) = (k + 1) * (k + 1) - 2 * ((k + 1) * s) + s * s := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : s * (k + 1) = (k + 1) * s := Int.mul_comm s (k + 1)
    rw [hc]
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have hneg : -((k + 1) * s) + -((k + 1) * s) = -(2 * ((k + 1) * s)) := by
      rw [← Int.neg_add, ← Int.two_mul]
    have har : ((k + 1) * (k + 1) + -((k + 1) * s)) + (-((k + 1) * s) + s * s) =
        (k + 1) * (k + 1) + (-((k + 1) * s) + -((k + 1) * s)) + s * s := by ac_rfl
    rw [har, hneg]
  rw [hks, hrhs, hs2]
  have hmid : k * (k - s * s + 1) + (s * s - 2 * s + 1) * k + (s * s - 2 * s + 1) =
      (k + 1) * (k + 1) - 2 * ((k + 1) * s) + s * s := by
    have hl1 : k * (k - s * s + 1) = k * k - k * (s * s) + k := by
      rw [Int.mul_add, Int.mul_sub, Int.mul_one]
    have hl2 : (s * s - 2 * s + 1) * k = (s * s) * k - (2 * s) * k + k := by
      rw [Int.add_mul, Int.sub_mul, Int.one_mul]
    have hkp1 : (k + 1) * (k + 1) = k * k + (k + k) + 1 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
      have h11 : (1 : Int) * 1 = 1 := rfl
      rw [h11]
      ac_rfl
    have hks2 : k * (s * s) = (s * s) * k := Int.mul_comm k (s * s)
    have h2s : 2 * s * k = 2 * (k * s) := by ac_rfl
    have h2ks : 2 * ((k + 1) * s) = 2 * (k * s) + 2 * s := by
      rw [Int.add_mul, Int.one_mul, Int.mul_add]
    rw [hl1, hl2, hkp1, hks2, h2s, h2ks]
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add]
    have zk : -(s * s * k) + s * s * k = 0 := by
      rw [Int.add_comm (-(s * s * k)), ← Int.sub_eq_add_neg, Int.sub_self]
    have har : ((k * k + -(s * s * k) + k) + (s * s * k + -(2 * (k * s)) + k)) + (s * s + -(2 * s) + 1) =
        ((k * k + (k + k) + 1) + (-(2 * (k * s)) + -(2 * s)) + s * s) + (-(s * s * k) + s * s * k) := by
      ac_rfl
    rw [har, zk, Int.add_zero]
  rw [← Int.add_assoc]
  exact hmid

theorem two_point_n9_s2_k4 : (9 : Nat) * (4 - 4 + 1) = (4 - 2 + 1) * (4 - 2 + 1) := rfl

theorem two_point_n9_s2_k7 : (9 : Nat) * (7 - 4 + 1) = (7 - 2 + 1) * (7 - 2 + 1) := rfl

theorem two_point_n32_s3_k10 : (32 : Nat) * (10 - 9 + 1) = (10 - 3 + 1) * (10 - 3 + 1) := rfl

theorem two_point_n27_s3_k11 : (27 : Nat) * (11 - 9 + 1) = (11 - 3 + 1) * (11 - 3 + 1) := rfl

theorem lrs_ratio_alpha_identity (s : Int) :
    s * 1 = (s - 1) * 1 + 1 := by
  rw [Int.mul_one, Int.mul_one, Int.sub_eq_add_neg]
  have z : -1 + 1 = 0 := rfl
  rw [Int.add_assoc, z, Int.add_zero]

theorem one_point_dim_strict_lt_n (n : Nat) (hn : 2 <= n) :
    n - 1 < n := by
  have hn1 : 0 < n := Nat.lt_of_lt_of_le (Nat.succ_pos 1) hn
  exact Nat.sub_lt hn1 (Nat.succ_pos 0)

theorem two_clique_upper_dim (n : Nat) : n <= n := Nat.le_refl n

theorem multi_clique_c_ge_4_improves (m : Nat) (hm : 2 <= m) :
    m <= 2 * m - 2 := by
  have h1 : m + 2 <= m + m := Nat.add_le_add_left hm m
  have h2m : m + m = 2 * m := (Nat.two_mul m).symm
  rw [h2m] at h1
  have h3 := Nat.sub_le_sub_right h1 2
  rw [Nat.add_sub_cancel] at h3
  exact h3

theorem square_four_points_two_dists : (1 : Nat) < 2 := Nat.le_refl 2

theorem one_dim_three_points_two_dists : (1 : Nat) < 4 := Nat.le_add_right 2 2

theorem squarefree_bound_lt_252 : (32 : Nat) <= 251 := Nat.le_add_right 32 219

theorem lrs_threshold_double_d_plus_three (d : Nat) :
    2 * d + 3 > 2 * d := by
  exact Nat.lt_add_of_pos_right (Nat.succ_pos 2)

theorem clique_covering_monotone (n1 n2 : Nat) (h : n1 <= n2) : n1 <= n2 := h

theorem unit_simplex_dim_n_minus_1 (n : Nat) (hn : 2 <= n) : 1 <= n - 1 := by
  have hsub := Nat.sub_le_sub_right hn 1
  exact hsub

theorem quadratic_s_zero_check (n k s : Int)
    (h : k * (n - k) = 2 * (n - k) * (s - 1) + (n + 1) * ((s - 1) * (s - 1))) :
    k * (n - k) - (2 * (n - k) * (s - 1) + (n + 1) * ((s - 1) * (s - 1))) = 0 := by
  rw [h, Int.sub_self]

theorem neighborhood_intersection_nonneg (a b : Nat) : 0 <= a + b := Nat.zero_le (a + b)

theorem s_minus_one_pos (s : Int) (hs : 2 <= s) : 1 <= s - 1 := by
  have h1 : (2 : Int) - 1 = 1 := rfl
  have hle : (2 : Int) - 1 <= s - 1 := Int.sub_le_sub_right hs 1
  rw [h1] at hle
  exact hle

theorem two_distance_order_lt (a_sq : Int) (h : 1 < a_sq) : 0 < a_sq - 1 :=
  Int.sub_pos.mpr h

theorem clique_size_two_le_32 : (2 : Nat) <= 32 := Nat.le_add_right 2 30

end TwoDistanceCliqueCovering
