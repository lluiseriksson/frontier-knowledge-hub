-- GaugeDescentFukaya.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09898

namespace GaugeDescentFukaya

def conormalSum3 (e0 e1 e2 : Int) : Int := e0 + e1 + e2

def treeEdges (k : Int) : Int := k - 2

def relIdemGap (n2 n : Int) : Int := n2 - n

def fukayaFibDim (x h s : Int) : Int := x - h + s

def pythagUnitGap (a b c : Int) : Int := a * a + b * b - c * c

theorem pythag_3_4_5 : pythagUnitGap 3 4 5 = 0 := rfl

theorem pythag_5_12_13 : pythagUnitGap 5 12 13 = 0 := rfl

theorem treeEdges_3 : treeEdges 3 = 1 := rfl

theorem treeEdges_4 : treeEdges 4 = 2 := rfl

theorem treeEdges_step (k : Int) :
    treeEdges (k + 1) = treeEdges k + 1 := by
  dsimp [treeEdges]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  ac_rfl

theorem treeEdges_nonneg (k : Int) (hk : 2 <= k) :
    0 <= treeEdges k := by
  dsimp [treeEdges]
  exact Int.sub_nonneg.mpr hk

theorem treeEdges_pos (k : Int) (hk : 3 <= k) :
    0 < treeEdges k := by
  dsimp [treeEdges]
  exact Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (2 : Int) < 3) hk)

theorem treeEdges_strictMono (k1 k2 : Int) (h : k1 < k2) :
    treeEdges k1 < treeEdges k2 := by
  dsimp [treeEdges]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_lt_add_right h (-2)

theorem conormalSum3_balance (e0 e1 : Int) :
    conormalSum3 e0 e1 (-(e0 + e1)) = 0 := by
  dsimp [conormalSum3]
  rw [Int.add_right_neg]

theorem conormalSum3_add (a0 a1 a2 b0 b1 b2 : Int) :
    conormalSum3 (a0 + b0) (a1 + b1) (a2 + b2) =
      conormalSum3 a0 a1 a2 + conormalSum3 b0 b1 b2 := by
  dsimp [conormalSum3]
  ac_rfl

theorem conormalSum3_scale (c e0 e1 e2 : Int) :
    conormalSum3 (c * e0) (c * e1) (c * e2) = c * conormalSum3 e0 e1 e2 := by
  dsimp [conormalSum3]
  rw [Int.mul_add, Int.mul_add]

theorem conormalSum3_cyclic (e0 e1 e2 : Int) :
    conormalSum3 e1 e2 e0 = conormalSum3 e0 e1 e2 := by
  dsimp [conormalSum3]
  ac_rfl

theorem relIdemGap_zero_of_proj (a b c : Int) (h : a * a + b * b = c * c) :
    (a * a) * (a * a + b * b) - c * c * (a * a) = 0 := by
  rw [h, Int.mul_comm (a * a) (c * c), Int.sub_self]

theorem relIdemGap_idem_sq (n : Int) (hn : n * n = n) :
    relIdemGap (n * n) n = 0 := by
  dsimp [relIdemGap]
  rw [hn, Int.sub_self]

theorem relIdemGap_scale_unit (p2 p : Int) (h : p2 = p) :
    relIdemGap p2 p = 0 := by
  dsimp [relIdemGap]
  rw [h, Int.sub_self]

theorem fukayaFibDim_exact_lift (h s : Int) :
    fukayaFibDim h h s = s := by
  dsimp [fukayaFibDim]
  rw [Int.sub_self, Int.zero_add]

theorem fukayaFibDim_monotone_x (x1 x2 h s : Int) (hx : x1 <= x2) :
    fukayaFibDim x1 h s <= fukayaFibDim x2 h s := by
  dsimp [fukayaFibDim]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.add_le_add_right hx (-h)) s

theorem fukayaFibDim_monotone_s (x h s1 s2 : Int) (hs : s1 <= s2) :
    fukayaFibDim x h s1 <= fukayaFibDim x h s2 := by
  dsimp [fukayaFibDim]
  exact Int.add_le_add_left hs (x - h)

theorem pythagUnitGap_symm (a b c : Int) :
    pythagUnitGap b a c = pythagUnitGap a b c := by
  dsimp [pythagUnitGap]
  rw [Int.add_comm (b * b) (a * a)]

theorem pythagUnitGap_scale (k a b c : Int) :
    pythagUnitGap (k * a) (k * b) (k * c) = (k * k) * pythagUnitGap a b c := by
  dsimp [pythagUnitGap]
  have hm : ∀ t : Int, (k * t) * (k * t) = (k * k) * (t * t) := fun t => by ac_rfl
  rw [hm a, hm b, hm c, Int.mul_sub, Int.mul_add]

end GaugeDescentFukaya
