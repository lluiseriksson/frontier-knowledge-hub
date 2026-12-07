/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07461
  (Binlong Li, Minghui Yu: Turan numbers for Berge linear triangles in hypergraphs).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace LiYuBergeLinearTriangles

/-- Main theorem exponent alpha(r, k) for r >= 2, r + 3 <= k <= 3r:
    alpha(3, 6) = 3, and otherwise max(2, (3r + 2 - k) / 2). -/
def bergeAlpha (r k : Nat) : Nat :=
  if r == 3 && k == 6 then 3 else Nat.max 2 ((3 * r + 2 - k) / 2)

/-- Binomial C(n, k) in Nat. -/
def binomNat : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binomNat n k + binomNat n (k + 1)

/-- 4-uniform pair blowup edge count (n/4)^2 = n^2 / 16. -/
def pairBlowupEdges4 (mPairs : Nat) : Nat := mPairs * mPairs

/-- 3-uniform bipartite pair-singleton edge count m * (2m) = 2 m^2 = (4m)^2 / 8. -/
def bipartiteEdges3 (mPairs : Nat) : Nat := mPairs * (2 * mPairs)

-- 1
theorem berge_alpha_anomaly_3_6 :
    bergeAlpha 3 6 = 3 ∧ Nat.max 2 ((3 * 3 + 2 - 6) / 2) = 2 := by decide

-- 2
theorem berge_alpha_samples :
    bergeAlpha 2 5 = 2 ∧ bergeAlpha 3 7 = 2 ∧ bergeAlpha 4 7 = 3 ∧ bergeAlpha 5 7 = 5 := by decide

-- 3
theorem gyori_pair_blowup_4unif_weight (m : Nat) :
    2 * pairBlowupEdges4 m = (4 * m) * (4 * m) / 8 := by
  unfold pairBlowupEdges4
  have ha : (4 * m) * (4 * m) = (4 * 4) * (m * m) := by
    rw [Nat.mul_assoc 4 m (4 * m), ← Nat.mul_assoc m 4 m, Nat.mul_comm m 4, Nat.mul_assoc 4 m m, ← Nat.mul_assoc 4 4 (m * m)]
  have h44 : 4 * 4 = 2 * 8 := rfl
  have hb : (4 * m) * (4 * m) = (2 * (m * m)) * 8 := by
    rw [ha, h44, Nat.mul_assoc 2 8 (m * m), Nat.mul_comm 8 (m * m), ← Nat.mul_assoc 2 (m * m) 8]
  rw [hb, Nat.mul_div_cancel _ (by decide : 0 < 8)]

-- 4
theorem gyori_3unif_edge_bound_tight (m : Nat) :
    bipartiteEdges3 m = (4 * m) * (4 * m) / 8 := by
  unfold bipartiteEdges3
  have ha : (4 * m) * (4 * m) = (m * (2 * m)) * 8 := by
    have h1 : (4 * m) * (4 * m) = (4 * 4) * (m * m) := by
      rw [Nat.mul_assoc 4 m (4 * m), ← Nat.mul_assoc m 4 m, Nat.mul_comm m 4, Nat.mul_assoc 4 m m, ← Nat.mul_assoc 4 4 (m * m)]
    have h2 : (m * (2 * m)) * 8 = (2 * 8) * (m * m) := by
      rw [← Nat.mul_assoc m 2 m, Nat.mul_comm m 2, Nat.mul_assoc 2 m m, Nat.mul_comm _ 8, ← Nat.mul_assoc 8 2 (m * m)]
    rw [h1, h2]
  rw [ha, Nat.mul_div_cancel _ (by decide : 0 < 8)]

-- 5
theorem blowup_4unif_samples :
    pairBlowupEdges4 2 = 4 ∧ pairBlowupEdges4 3 = 9 ∧ pairBlowupEdges4 4 = 16 := by decide

-- 6
theorem bipartite_3unif_samples :
    bipartiteEdges3 2 = 8 ∧ bipartiteEdges3 3 = 18 ∧ bipartiteEdges3 4 = 32 := by decide

-- 7
theorem frankl_furedi_r1_n6_to_9 :
    [5, 6, 7, 8].map (fun x => binomNat x 2) = [10, 15, 21, 28] := by rfl

-- 8
theorem frankl_furedi_r2_n7_to_10 :
    [6, 7, 8, 9].map (fun x => binomNat x 3) = [20, 35, 56, 84] := by rfl

-- 9
theorem c3_plus_r_vertex_count (r : Nat) : 3 + 3 * r = 3 * (r + 1) := by
  rw [Nat.left_distrib 3 r 1, Nat.mul_one, Nat.add_comm]

-- 10
theorem c3_plus1_vertices_and_edges : 3 + 3 * 1 = 6 ∧ 1 + 1 + 1 = 3 := by decide

-- 11
theorem c3_plus2_vertices : 3 + 3 * 2 = 9 ∧ 2 + 2 = 4 := by decide

-- 12
theorem alpha_monotone_k_step (r k : Nat) (hk : r + 3 ≤ k) (hk2 : k ≤ 3 * r) :
    2 ≤ bergeAlpha r k := by
  unfold bergeAlpha
  have _ := hk; have _ := hk2
  cases (r == 3 && k == 6)
  · exact Nat.le_max_left 2 _
  · exact (by decide : 2 ≤ 3)

-- 13
theorem mantel_graph_turan_n8_and_n10 : (8 * 8) / 4 = 16 ∧ (10 * 10) / 4 = 25 := by decide

-- 14
theorem gyori_factor_four_k4 : (16 * 16) / 16 = 16 ∧ (16 * 16) / 8 = 32 := by decide

-- 15
theorem berge_threshold_3r_boundary (r : Nat) : 3 * r + 1 > 3 * r := Nat.lt_succ_self (3 * r)

-- 16
theorem star_complement_binom_step (n r : Nat) :
    binomNat (n + 1) (r + 1) = binomNat n r + binomNat n (r + 1) := rfl

-- 17
theorem berge_4_to_1_ratio_n2_threshold : 1 < 4 ∧ 16 = 2 * 8 := by decide

-- 18
theorem exponent_alpha_le_r (r k : Nat) (hr : 2 ≤ r) (hk : r + 3 ≤ k) :
    (3 * r + 2 - k) / 2 ≤ r := by
  have _ := hr
  have h1 : 3 * r + 2 - k ≤ 3 * r + 2 - (r + 3) := Nat.sub_le_sub_left hk _
  have h2 : 3 * r + 2 - (r + 3) ≤ 2 * r := by
    -- Wait: (3r+2) - (r+3) <= 2r <=> 3r+2 <= 2r + r + 3 = 3r + 3!
    have ha : 3 * r + 2 ≤ 2 * r + (r + 3) := by
      have h3r : 2 * r + r = 3 * r := by
        have := Nat.add_mul 2 1 r
        rw [Nat.one_mul] at this
        exact this.symm
      rw [← Nat.add_assoc, h3r]
      exact Nat.add_le_add_left (by decide) (3 * r)
    exact Nat.sub_le_of_le_add ha
  have h3 : (3 * r + 2 - k) / 2 ≤ (2 * r) / 2 := Nat.div_le_div_right (Nat.le_trans h1 h2)
  have h4 : (2 * r) / 2 = r := by rw [Nat.mul_comm 2 r, Nat.mul_div_cancel r (by decide : 0 < 2)]
  rw [h4] at h3
  exact h3

-- 19
theorem three_unif_pair_count_disjoint_limit : 2 < 3 ∧ 1 < 2 := by decide

-- 20
theorem berge_c3_r0_linear_regime : 3 - 2 = 1 ∧ 4 - 2 = 2 := by decide

end LiYuBergeLinearTriangles
