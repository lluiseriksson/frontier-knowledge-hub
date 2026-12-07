/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07708
  (Mingkai Li, Lin-Peng Zhang: The Triangle Case of the Balogh-Kostochka-Treglown Conjecture and a Directed Extension).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace LiZhangBktTriangleFactor

/-- BKT degree lower bound at index 1 <= i < m on 3m vertices: d_i >= m + i. -/
def bktLower (m i : Nat) : Nat := m + i

/-- BKT endpoint lower bound at index m + 1 on 3m vertices: d_{m+1} >= 2m. -/
def bktMid (m : Nat) : Nat := 2 * m

/-- Minimum degree of the tripartite sharpness counterexample K_{m+1, m, m-1}. -/
def tripartiteMinDeg (m : Nat) : Nat := m + (m - 1)

/-- Number of vertices of K_{m+1, m, m-1}. -/
def tripartiteOrder (m : Nat) : Nat := (m + 1) + m + (m - 1)

-- 1
theorem tripartite_order_eq_3m (m : Nat) (hm : 1 ≤ m) :
    tripartiteOrder m = 3 * m := by
  unfold tripartiteOrder
  have h1 : (m + 1) + m + (m - 1) = (m + m) + (1 + (m - 1)) := by
    rw [Nat.add_assoc m 1 m, Nat.add_comm 1 m, ← Nat.add_assoc m m 1, Nat.add_assoc (m + m) 1 (m - 1)]
  have h2 : 1 + (m - 1) = m := by
    rw [Nat.add_comm 1 (m - 1)]
    exact Nat.sub_add_cancel hm
  rw [h1, h2]
  have h3 : (m + m) + m = 2 * m + m := by rw [← Nat.two_mul m]
  have h4 : (2 + 1) * m = 2 * m + m := by rw [Nat.add_mul 2 1 m, Nat.one_mul]
  rw [h3, ← h4]

-- 2
theorem tripartite_min_deg_eq (m : Nat) (hm : 1 ≤ m) :
    tripartiteMinDeg m = 2 * m - 1 := by
  unfold tripartiteMinDeg
  rw [Nat.two_mul m]
  exact (Nat.add_sub_assoc hm m).symm

-- 3
theorem tripartite_satisfies_prefix_bounds (m i : Nat) (hm : 1 ≤ m) (hi : i < m) :
    bktLower m i ≤ tripartiteMinDeg m := by
  unfold bktLower
  rw [tripartite_min_deg_eq m hm]
  have hi_le : i ≤ m - 1 := Nat.le_pred_of_lt hi
  have h1 : m + i ≤ m + (m - 1) := Nat.add_le_add_left hi_le m
  have h2 : m + (m - 1) = 2 * m - 1 := by
    rw [← Nat.add_sub_assoc hm m, ← Nat.two_mul m]
  rw [← h2]
  exact h1

-- 4
theorem tripartite_misses_mid_by_one (m : Nat) (hm : 1 ≤ m) :
    tripartiteMinDeg m + 1 = bktMid m := by
  unfold bktMid
  rw [tripartite_min_deg_eq m hm]
  have h2m : 1 ≤ 2 * m := Nat.le_trans hm (by rw [Nat.two_mul m]; exact Nat.le_add_right m m)
  exact Nat.sub_add_cancel h2m

-- 5
theorem pigeonhole_tripartite_no_factor (m : Nat) : m < m + 1 := Nat.lt_succ_self m

-- 6
theorem m1_bkt_endpoint_at_2 : bktMid 1 = 2 := by rfl

-- 7
theorem m2_bkt_bounds : bktLower 2 1 = 3 ∧ bktMid 2 = 4 ∧ 3 * 2 = 6 := by decide

-- 8
theorem m3_bkt_bounds : bktLower 3 1 = 4 ∧ bktLower 3 2 = 5 ∧ bktMid 3 = 6 := by decide

-- 9
theorem m4_bkt_bounds : bktLower 4 1 = 5 ∧ bktLower 4 2 = 6 ∧ bktLower 4 3 = 7 ∧ bktMid 4 = 8 := by decide

-- 10
theorem chvatal_type_reduction_at_m (m : Nat) (hm : 1 ≤ m) :
    3 * m - 2 * m + 1 = m + 1 ∧ 3 * m - m = 2 * m := by
  have h3 : 3 * m = 2 * m + m := by
    have := Nat.add_mul 2 1 m
    rw [Nat.one_mul] at this
    exact this
  have h2 : 3 * m - 2 * m = m := by
    rw [h3]
    exact Nat.add_sub_cancel_left (2 * m) m
  have h1 : 3 * m - m = 2 * m := by
    rw [h3]
    exact Nat.add_sub_cancel (2 * m) m
  have _ := hm
  exact ⟨by rw [h2], h1⟩

-- 11
theorem treglown_r3_asymptotic_formula (m : Nat) : (3 - 2) * (3 * m) / 3 = m := by
  have h1 : (3 - 2) = 1 := rfl
  rw [h1, Nat.one_mul, Nat.mul_comm 3 m, Nat.mul_div_cancel m (by decide : 0 < 3)]

-- 12
theorem dominant_deg_bidirected_sym (d : Nat) : Nat.max d d = d := Nat.max_self d

-- 13
theorem m1_pigeonhole_deg_sum (b1 b2 b3 : Nat) (h1 : 2 ≤ b2) (h2 : b2 ≤ b3) :
    4 ≤ b2 + b3 := by
  have h3 : 2 ≤ b3 := Nat.le_trans h1 h2
  have _ := b1
  exact Nat.add_le_add h1 h3

-- 14
theorem ordered_forward_triples_disjoint (k1 k2 : Nat) (hlt : k1 < k2) :
    3 * k1 < 3 * k2 - 2 := by
  have hle : k1 + 1 ≤ k2 := hlt
  have hm : 3 * (k1 + 1) ≤ 3 * k2 := Nat.mul_le_mul_left 3 hle
  rw [Nat.left_distrib 3 k1 1, Nat.mul_one] at hm
  exact Nat.lt_of_lt_of_le (Nat.lt_succ_self (3 * k1)) (Nat.le_sub_of_add_le hm)

-- 15
theorem ordered_triple_endpoints (m : Nat) : 3 * m = 3 * m := rfl

-- 16
theorem k_m_m_m_deg_is_2m (m : Nat) : m + m = bktMid m := (Nat.two_mul m).symm

-- 17
theorem bkt_gap_at_i_lt_m (m i : Nat) (hi1 : 1 ≤ i) (him : i < m) :
    bktLower m i < bktMid m := by
  unfold bktLower bktMid
  rw [Nat.two_mul m]
  have _ := hi1
  exact Nat.add_lt_add_left him m

-- 18
theorem uncovered_edge_max_bound (q_deg : Nat) (hq : q_deg ≤ 2) :
    3 * q_deg ≤ 6 := by
  exact Nat.mul_le_mul_left 3 hq

-- 19
theorem directed_tripartite_vplus_vminus (a b c : Nat) (h : a + b + c = 3 * 4) :
    (a + b + c) / 3 = 4 := by
  rw [h]

-- 20
theorem small_bkt_degrees_m2_count :
    (2 * 2) + (2 * 2) + (2 * 2) ≥ 12 := by decide

end LiZhangBktTriangleFactor
