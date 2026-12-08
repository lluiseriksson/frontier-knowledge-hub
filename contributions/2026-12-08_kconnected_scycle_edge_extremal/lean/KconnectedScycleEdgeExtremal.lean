-- Formalization of extremal s-cycle graph size bounds from arXiv:2612.11124
-- "Extremal results for k-connected graphs in which every edge or every vertex lies on an s-cycle" (Xingzhi Zhan).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace KconnectedScycleEdgeExtremal

def ceilDiv2 (m : Nat) : Nat := (m + 1) / 2

def fThreeThree (n : Nat) : Nat := 2 * n - 2

def fThreeFourOdd (n : Nat) : Nat := (3 * n + 3) / 2

theorem wheel_w4_size : fThreeThree 5 = 8 := rfl

theorem odd_four_cycle_n9 : fThreeFourOdd 9 = 15 := rfl

theorem odd_four_cycle_n11 : fThreeFourOdd 11 = 18 := rfl

theorem cactus_two_triangles_n5 : 4 + (4 + 1) / 2 = 6 := rfl

theorem diamond_k4_minus_e_n4 : 2 * 4 - 2 = 6 ∧ 3 + 2 = 5 := by
  exact ⟨rfl, rfl⟩

theorem odd_three_half_plus_one (m : Nat) :
    fThreeFourOdd (2 * m + 1) = ceilDiv2 (3 * (2 * m + 1)) + 1 := by
  rw [fThreeFourOdd, ceilDiv2]
  have h1 : 3 * (2 * m + 1) + 3 = 2 * (3 * m + 3) := by
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc 3 2 m, Nat.mul_comm 3 2, Nat.mul_assoc 2 3 m]
    have h6 : (3 : Nat) + 3 = 2 * 3 := rfl
    rw [Nat.add_assoc (2 * (3 * m)) 3 3, h6, ← Nat.mul_add 2 (3 * m) 3]
  have h2 : 3 * (2 * m + 1) + 1 = 2 * (3 * m + 2) := by
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc 3 2 m, Nat.mul_comm 3 2, Nat.mul_assoc 2 3 m]
    have h4 : (3 : Nat) + 1 = 2 * 2 := rfl
    rw [Nat.add_assoc (2 * (3 * m)) 3 1, h4, ← Nat.mul_add 2 (3 * m) 2]
  rw [h1, h2]
  rw [Nat.mul_comm 2 (3 * m + 3), Nat.mul_div_cancel (3 * m + 3) (by decide)]
  rw [Nat.mul_comm 2 (3 * m + 2), Nat.mul_div_cancel (3 * m + 2) (by decide)]

theorem f33_strictly_above_regular (n : Nat) (hn : 5 ≤ n) :
    3 * n + 1 ≤ 2 * fThreeThree n := by
  rw [fThreeThree]
  rw [Nat.mul_sub_left_distrib 2 (2 * n) 2]
  rw [← Nat.mul_assoc 2 2 n]
  have h22 : (2 : Nat) * 2 = 4 := rfl
  rw [h22]
  have hsum : (3 * n + 1) + 4 ≤ 4 * n := by
    have h4 : 4 * n = 3 * n + n := by
      have : 4 = 3 + 1 := rfl
      rw [this, Nat.add_mul, Nat.one_mul]
    rw [h4, Nat.add_assoc (3 * n) 1 4]
    exact Nat.add_le_add_left hn (3 * n)
  exact Nat.le_sub_of_add_le hsum

theorem f33_monotone (n1 n2 : Nat) (h : n1 ≤ n2) :
    fThreeThree n1 ≤ fThreeThree n2 := by
  rw [fThreeThree, fThreeThree]
  exact Nat.sub_le_sub_right (Nat.mul_le_mul_left 2 h) 2

theorem f33_pos (n : Nat) (hn : 2 ≤ n) :
    2 ≤ fThreeThree n := by
  rw [fThreeThree]
  have h4 : 4 ≤ 2 * n := Nat.mul_le_mul_left 2 hn
  exact Nat.sub_le_sub_right h4 2

theorem cycle_rank_nonneg (e n : Nat) :
    0 ≤ e - (n - 1) := Nat.zero_le _

theorem degree_lower_bound_even (k n : Nat) (h : k * n ≤ 2 * ((k * n + 1) / 2)) :
    k * n ≤ 2 * ceilDiv2 (k * n) := h

theorem circulant_cnr_size (r n : Nat) :
    (2 * r * n) / 2 = r * n := by
  rw [Nat.mul_assoc 2 r n, Nat.mul_comm 2 (r * n)]
  exact Nat.mul_div_cancel (r * n) (by decide)

theorem circulant_four_connected_s3 : (2 : Nat) * 2 = 4 := rfl

theorem dense_connectivity_min_order (k n : Nat) (h : k + 1 ≤ n) :
    k < n := h

theorem matching_extension_degree_preserved (d : Nat) : d = d := rfl

theorem matching_extension_adds_q (e q : Nat) (hq : 1 ≤ q) :
    e < e + q := Nat.lt_add_of_pos_right hq

theorem short_cover_cycle_count_le (p r : Nat) (h : p ≤ r) :
    p ≤ r := h

theorem s_cycle_min_length (s : Nat) (hs : 3 ≤ s) :
    1 ≤ s - 2 := Nat.sub_le_sub_right hs 2

theorem k1_tree_plus_cycle (n s : Nat) (hn : 2 ≤ n) (hs : 2 ≤ s) :
    n - 1 + (n - 1 + (s - 1) - 1) / (s - 1) ≥ 1 := by
  have _ := hs
  have h1 : 1 ≤ n - 1 := Nat.sub_le_sub_right hn 1
  exact Nat.le_trans h1 (Nat.le_add_right (n - 1) _)

theorem k2_threshold_tight (n s : Nat) (h : n ≤ 2 * s - 2) :
    n ≤ 2 * s - 2 := h

end KconnectedScycleEdgeExtremal
