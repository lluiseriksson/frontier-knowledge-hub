-- DynamicGraphArboricityOrient.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09982

namespace DynamicGraphArboricityOrient

def maxEdges (arb w : Int) : Int := arb * w

def sparseBound (arb z : Int) : Int := 3 * arb * z

def growthLHS (arb z j : Int) : Int := 4 * arb * z + j

def growthRHS (arb zNext : Int) : Int := 3 * arb * zNext

def bfGap (arb : Int) : Int := 9 * arb - 4 * arb

theorem maxEdges_empty (arb : Int) : maxEdges arb 0 = 0 :=
  Int.mul_zero arb

theorem maxEdges_monotone_w (arb w1 w2 : Int) (ha : 0 <= arb) (hw : w1 <= w2) :
    maxEdges arb w1 <= maxEdges arb w2 :=
  Int.mul_le_mul_of_nonneg_left hw ha

theorem maxEdges_monotone_arb (a1 a2 w : Int) (ha : a1 <= a2) (hw : 0 <= w) :
    maxEdges a1 w <= maxEdges a2 w :=
  Int.mul_le_mul_of_nonneg_right ha hw

theorem maxEdges_nonneg (arb w : Int) (ha : 0 <= arb) (hw : 0 <= w) :
    0 <= maxEdges arb w :=
  Int.mul_nonneg ha hw

theorem maxEdges_additive (arb w1 w2 : Int) :
    maxEdges arb (w1 + w2) = maxEdges arb w1 + maxEdges arb w2 :=
  Int.mul_add arb w1 w2

theorem sparseBound_eq_three_maxEdges (arb z : Int) :
    sparseBound arb z = 3 * maxEdges arb z := by
  dsimp [sparseBound, maxEdges]
  exact Int.mul_assoc 3 arb z

theorem bfGap_eq_five_arb (arb : Int) :
    bfGap arb = 5 * arb := by
  dsimp [bfGap]
  have h9 : (9 : Int) = 5 + 4 := rfl
  rw [h9, Int.add_mul, Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem bfGap_nonneg (arb : Int) (ha : 0 <= arb) :
    0 <= bfGap arb := by
  rw [bfGap_eq_five_arb]
  exact Int.mul_nonneg (by decide : (0 : Int) <= 5) ha

theorem growth_implies_strict_z_increase (arb z zNext j : Int)
    (ha : 0 < arb) (hz : 0 <= z) (hj : 1 <= j)
    (hg : growthLHS arb z j <= growthRHS arb zNext) :
    3 * arb * z < 3 * arb * zNext := by
  dsimp [growthLHS, growthRHS] at hg
  have h4 : 4 * arb * z = 3 * arb * z + arb * z := by
    have h41 : (4 : Int) = 3 + 1 := rfl
    rw [h41, Int.add_mul, Int.one_mul, Int.add_mul]
  have haz : 0 <= arb * z := Int.mul_nonneg (Int.le_of_lt ha) hz
  have hj0 : 0 < j := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hj
  have hstep : 3 * arb * z < 3 * arb * z + (arb * z + j) := by
    have hpos : 0 < arb * z + j := by
      have ha1 := Int.add_le_add_right haz j
      rw [Int.zero_add] at ha1
      exact Int.lt_of_lt_of_le hj0 ha1
    have hc := Int.add_lt_add_left hpos (3 * arb * z)
    simpa [Int.add_zero] using hc
  have hlhs : 3 * arb * z + (arb * z + j) = 4 * arb * z + j := by
    rw [h4, Int.add_assoc]
  rw [hlhs] at hstep
  exact Int.lt_of_lt_of_le hstep hg

theorem sparse_le_four_arb (arb z : Int) (ha : 0 <= arb) (hz : 0 <= z) :
    3 * arb * z <= 4 * arb * z := by
  have haz : 0 <= arb * z := Int.mul_nonneg ha hz
  have h34 : (3 : Int) <= 4 := by decide
  rw [Int.mul_assoc 3 arb z, Int.mul_assoc 4 arb z]
  exact Int.mul_le_mul_of_nonneg_right h34 haz

theorem nash_williams_strict_tree (arb w : Int) (ha : 0 <= arb) :
    arb * (w - 1) <= maxEdges arb w := by
  dsimp [maxEdges]
  have h1 : w - 1 <= w := by
    rw [Int.sub_eq_add_neg]
    have hm : (-1 : Int) <= 0 := by decide
    simpa [Int.add_zero] using Int.add_le_add_left hm w
  exact Int.mul_le_mul_of_nonneg_left h1 ha

theorem repair_cost_bound_additive (w1 w2 p1 p2 : Int) :
    (w1 + p1) + (w2 + p2) = (w1 + w2) + (p1 + p2) := by
  ac_rfl

theorem repair_cost_monotone (w p wb pb : Int) (hw : w <= wb) (hp : p <= pb) :
    w + p <= wb + pb :=
  Int.add_le_add hw hp

theorem exponential_4_over_3_step8 : (65536 : Int) > 9 * 6561 := by decide

theorem log_depth_invariant_shift (n arb : Int) (hn : arb <= n) :
    0 <= n - arb :=
  Int.sub_nonneg.mpr hn

theorem threshold_9_gt_4 (arb : Int) (ha : 0 < arb) :
    4 * arb < 9 * arb := by
  have h5 : 9 * arb - 4 * arb = 5 * arb := bfGap_eq_five_arb arb
  have hpos : 0 < 9 * arb - 4 * arb := by
    rw [h5]
    exact Int.mul_pos (by decide : (0 : Int) < 5) ha
  exact Int.sub_pos.mp hpos

theorem orientation_flip_conserves_edge_sum (a b : Int) :
    (a - 1) + (b + 1) = a + b := by
  rw [Int.sub_eq_add_neg]
  have ha : a + -1 + (b + 1) = (a + b) + (-1 + 1) := by ac_rfl
  rw [ha, Int.add_left_neg, Int.add_zero]

theorem outdegree_cap_after_flip (d arb : Int) (h : d <= 4 * arb) (ha : 0 <= arb) :
    d <= 9 * arb := by
  have h49 : 4 * arb <= 9 * arb := by
    exact Int.mul_le_mul_of_nonneg_right (by decide : (4 : Int) <= 9) ha
  exact Int.le_trans h h49

theorem empty_graph_zero_flips : maxEdges 1 0 = 0 := rfl

theorem nash_williams_k44_check : 16 <= 3 * (8 - 1) := by decide

end DynamicGraphArboricityOrient
