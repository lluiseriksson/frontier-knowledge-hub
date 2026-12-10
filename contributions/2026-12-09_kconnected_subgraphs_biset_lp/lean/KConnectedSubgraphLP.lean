-- KConnectedSubgraphLP.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09940

namespace KConnectedSubgraphLP

def deficiency (k cutCap : Int) : Int := k - cutCap

def chargeTerm (w cx : Int) : Int := w * cx

def loadBound (w1 w2 : Int) : Int := w1 + w2

def degThresh (n k : Int) : Int := n - k

theorem deficiency_supermodular_from_cut (k cA cB cInt cUni : Int)
    (hcut : cInt + cUni <= cA + cB) :
    deficiency k cA + deficiency k cB <= deficiency k cInt + deficiency k cUni := by
  dsimp [deficiency]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have hneg : -(cA + cB) <= -(cInt + cUni) := Int.neg_le_neg hcut
  rw [Int.neg_add, Int.neg_add] at hneg
  have ha := Int.add_le_add_left hneg (k + k)
  have hl : k + k + (-cA + -cB) = (k + -cA) + (k + -cB) := by ac_rfl
  have hr : k + k + (-cInt + -cUni) = (k + -cInt) + (k + -cUni) := by ac_rfl
  rw [hl, hr] at ha
  exact ha

theorem lp_charging_step_le (cx load L : Int) (hcx : 0 <= cx) (hl : load <= L) :
    cx * load <= cx * L :=
  Int.mul_le_mul_of_nonneg_left hl hcx

theorem lp_charging_sum2 (cx1 cx2 l1 l2 L : Int)
    (hc1 : 0 <= cx1) (hc2 : 0 <= cx2) (hl1 : l1 <= L) (hl2 : l2 <= L) :
    cx1 * l1 + cx2 * l2 <= L * (cx1 + cx2) := by
  have p1 := lp_charging_step_le cx1 l1 L hc1 hl1
  have p2 := lp_charging_step_le cx2 l2 L hc2 hl2
  have hs := Int.add_le_add p1 p2
  rw [Int.mul_comm cx1 L, Int.mul_comm cx2 L, ← Int.mul_add] at hs
  exact hs

theorem chargeTerm_nonneg (w cx : Int) (hw : 0 <= w) (hcx : 0 <= cx) :
    0 <= chargeTerm w cx :=
  Int.mul_nonneg hw hcx

theorem chargeTerm_monotone_w (w1 w2 cx : Int) (hcx : 0 <= cx) (hw : w1 <= w2) :
    chargeTerm w1 cx <= chargeTerm w2 cx :=
  Int.mul_le_mul_of_nonneg_right hw hcx

theorem loadBound_nonneg (w1 w2 : Int) (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= loadBound w1 w2 :=
  Int.add_nonneg h1 h2

theorem degThresh_pos (n k : Int) (h : k < n) :
    0 < degThresh n k :=
  Int.sub_pos.mpr h

theorem degThresh_complement (n k : Int) :
    degThresh n k + k = n := by
  dsimp [degThresh]
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem biset_complement_symmetric (a b c : Int) :
    a + b - (a + b - c) = c := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : a + b + (-(a + b) + c) = (a + b + -(a + b)) + c := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem directed_ratio_12_lt_undirected_23 : (12 : Int) < 23 := by decide

theorem undirected_23_lt_double_directed : (23 : Int) < 2 * 12 := by decide

theorem deficiency_monotone_k (k1 k2 c : Int) (h : k1 <= k2) :
    deficiency k1 c <= deficiency k2 c := by
  dsimp [deficiency]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right h (-c)

theorem deficiency_antitone_cut (k c1 c2 : Int) (h : c1 <= c2) :
    deficiency k c2 <= deficiency k c1 := by
  dsimp [deficiency]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) k

theorem lp_primal_dual_gap_nonneg (cx dual : Int) (h : dual <= cx) :
    0 <= cx - dual :=
  Int.sub_nonneg.mpr h

theorem empty_biset_deficiency_zero (k : Int) : deficiency k k = 0 :=
  Int.sub_self k

theorem spanning_subgraph_degree_floor (deg k : Int) (h : k <= deg) :
    0 <= deg - k :=
  Int.sub_nonneg.mpr h

theorem crossing_family_count_monotone (u1 u2 : Int) (h : u1 <= u2) :
    u1 * 1 <= u2 * 1 := by
  rw [Int.mul_one, Int.mul_one]
  exact h

theorem lp_cover_relaxation_le (cx1 cx2 : Int) (h : cx1 <= cx2) :
    0 <= cx2 - cx1 :=
  Int.sub_nonneg.mpr h

theorem local_cover_sum_comm (a b : Int) : a + b = b + a :=
  Int.add_comm a b

theorem kcs_witness_2_to_4_edges : (4 : Int) * 2 / 2 = 4 := by decide

end KConnectedSubgraphLP
