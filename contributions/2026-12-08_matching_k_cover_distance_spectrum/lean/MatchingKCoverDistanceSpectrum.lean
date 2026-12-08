namespace MatchingKCoverDistanceSpectrum

def cliqueEdges (m : Nat) : Nat := (m * (m - 1)) / 2

theorem ait_ferhat_fail_hub_1 (k : Nat) :
    k * 1 < k + 1 := by
  rw [Nat.mul_one]
  exact Nat.lt_succ_self k

theorem ait_ferhat_fail_hub_2_exc_k2 : 2 * 2 < 7 - 2 := by decide

theorem ait_ferhat_fail_hub_2_exc_k3 : 3 * 2 < 9 - 2 := by decide

theorem extremal_join_vertex_count (k n : Nat) (h : k + 2 ≤ n) :
    1 + (k + 1) + (n - k - 2) = n := by
  have h1 : 1 + (k + 1) = k + 2 := by
    rw [Nat.add_comm 1 (k + 1), Nat.add_assoc k 1 1]
  have h2 : n - k - 2 = n - (k + 2) := Nat.sub_sub n k 2
  rw [h1, h2]
  exact Nat.add_sub_of_le h

theorem bipartite_balanced_partA_sum (k n : Nat) (h : k + 1 ≤ n) :
    (k + 1) + (n - k - 1) = n := by
  have h2 : n - k - 1 = n - (k + 1) := Nat.sub_sub n k 1
  rw [h2]
  exact Nat.add_sub_of_le h

theorem bipartite_balanced_partB_sum (n : Nat) (hn : 1 ≤ n) :
    1 + (n - 1) = n := by
  rw [Nat.add_comm 1 (n - 1)]
  exact Nat.sub_add_cancel hn

theorem bipartite_total_even (n : Nat) :
    n + n = 2 * n := (Nat.two_mul n).symm

theorem bipartite_extremal_fail_cover (k : Nat) :
    k * 1 < k + 1 := ait_ferhat_fail_hub_1 k

theorem rayleigh_wiener_lower_scale (w mu _n : Nat) (_hn : 0 < _n)
    (h : 2 * w ≤ _n * mu) :
    2 * w ≤ _n * mu := h

theorem minc_edge_distance_drop (d_old d_new : Nat) (h : d_new < d_old) :
    d_new + 1 ≤ d_old := h

theorem k2_v5_distance_diameter : (2 : Nat) + 0 = 2 := by decide

theorem perfect_matching_k1_case (m : Nat) :
    1 * m = m := Nat.one_mul m

theorem equitable_partition_size_join : (1 : Nat) + 1 + 1 = 3 := by decide

theorem equitable_partition_size_bip : (2 : Nat) + 2 = 4 := by decide

theorem clique_edges_k3 : cliqueEdges 3 = 3 := by decide

theorem clique_edges_k4 : cliqueEdges 4 = 6 := by decide

theorem matching_cover_hall_case (s n_s : Nat) (h : s ≤ 1 * n_s) :
    s ≤ n_s := by
  rw [Nat.one_mul] at h; exact h

theorem independent_set_upper_le_n (s n : Nat) (h : s ≤ n) :
    s ≤ n := h

theorem quotient_2x2_disc_nonneg (a _b _c d : Int) :
    0 ≤ (a - d) * (a - d) := by
  cases Int.le_total 0 (a - d) with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -(a - d) := by
      have hs : 0 ≤ 0 - (a - d) := Int.sub_nonneg.mpr h
      rw [Int.zero_sub] at hs
      exact hs
    have heq : -(a - d) * -(a - d) = (a - d) * (a - d) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← heq]
    exact Int.mul_nonneg hn hn

theorem quotient_2x2_trace_sq_identity (a d b c : Int) :
    (a + d) * (a + d) - 4 * (a * d - b * c) = (a - d) * (a - d) + 4 * (b * c) := by
  have h1 : (a + d) * (a + d) = a * a + 2 * (a * d) + d * d := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm d a, Int.two_mul,
        Int.add_assoc (a * a) (a * d) (a * d + d * d), ← Int.add_assoc (a * d) (a * d) (d * d),
        ← Int.add_assoc (a * a) (a * d + a * d) (d * d)]
  have h2 : (a - d) * (a - d) = a * a - 2 * (a * d) + d * d := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm d a, Int.two_mul]
    rw [@Int.sub_eq_add_neg (a * a - a * d) (a * d - d * d), @Int.sub_eq_add_neg (a * d) (d * d)]
    rw [@Int.neg_add (a * d) (-(d * d)), Int.neg_neg (d * d), @Int.sub_eq_add_neg (a * a) (a * d)]
    rw [Int.add_assoc (a * a) (-(a * d)) (-(a * d) + d * d)]
    rw [← Int.add_assoc (-(a * d)) (-(a * d)) (d * d), ← @Int.neg_add (a * d) (a * d)]
    rw [← Int.add_assoc (a * a) (-(a * d + a * d)) (d * d), ← @Int.sub_eq_add_neg (a * a) (a * d + a * d)]
  have h4 : 2 * (a * d) - 4 * (a * d) = - (2 * (a * d)) := by
    have h42 : (4 : Int) * (a * d) = 2 * (a * d) + 2 * (a * d) := by
      have : (4 : Int) = 2 + 2 := by decide
      rw [this, Int.add_mul]
    rw [h42, @Int.sub_eq_add_neg (2 * (a * d)) (2 * (a * d) + 2 * (a * d)), @Int.neg_add (2 * (a * d)) (2 * (a * d))]
    rw [← Int.add_assoc (2 * (a * d)) (-(2 * (a * d))) (-(2 * (a * d)))]
    rw [Int.add_right_neg, Int.zero_add]
  rw [h1, h2, Int.mul_sub 4 (a * d) (b * c)]
  rw [@Int.sub_eq_add_neg (a * a + 2 * (a * d) + d * d) (4 * (a * d) - 4 * (b * c))]
  rw [@Int.sub_eq_add_neg (4 * (a * d)) (4 * (b * c)), @Int.neg_add (4 * (a * d)) (-(4 * (b * c))), Int.neg_neg (4 * (b * c))]
  -- Simplify cleanly: move d*d and 4*(b*c) using h4
  have hs : a * a + 2 * (a * d) + d * d + (-(4 * (a * d)) + 4 * (b * c)) =
      a * a - 2 * (a * d) + d * d + 4 * (b * c) := by
    calc
      a * a + 2 * (a * d) + d * d + (-(4 * (a * d)) + 4 * (b * c))
        = (a * a + 2 * (a * d) + d * d + -(4 * (a * d))) + 4 * (b * c) :=
          (Int.add_assoc _ _ _).symm
      _ = (a * a + 2 * (a * d) + -(4 * (a * d)) + d * d) + 4 * (b * c) := by
          rw [Int.add_assoc (a * a + 2 * (a * d)) (d * d) (-(4 * (a * d))),
              Int.add_comm (d * d) (-(4 * (a * d))),
              ← Int.add_assoc (a * a + 2 * (a * d)) (-(4 * (a * d))) (d * d)]
      _ = (a * a + (2 * (a * d) - 4 * (a * d)) + d * d) + 4 * (b * c) := by
          rw [Int.add_assoc (a * a) (2 * (a * d)) (-(4 * (a * d))),
              ← @Int.sub_eq_add_neg (2 * (a * d)) (4 * (a * d))]
      _ = (a * a + -(2 * (a * d)) + d * d) + 4 * (b * c) := by rw [h4]
      _ = a * a - 2 * (a * d) + d * d + 4 * (b * c) := by
          rw [← @Int.sub_eq_add_neg (a * a) (2 * (a * d))]
  exact hs

end MatchingKCoverDistanceSpectrum
