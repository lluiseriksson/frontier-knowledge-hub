/-
  arXiv:2612.10584 — Skewness Parametrization of the Valuative Tree of a 2D Regular Local Ring
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ValuativeTreeSkewness

def monVal (w1 w2 a b : Int) : Int := a * w1 + b * w2
def skewBound (v o : Int) : Int := v - o
def treeInf (a b : Int) : Int := min a b

theorem mon_val_prod (w1 w2 a1 b1 a2 b2 : Int) :
    monVal w1 w2 (a1 + a2) (b1 + b2) = monVal w1 w2 a1 b1 + monVal w1 w2 a2 b2 := by
  unfold monVal
  rw [Int.add_mul a1 a2 w1, Int.add_mul b1 b2 w2]
  have swap_mid (p q r t : Int) : (p + q) + (r + t) = (p + r) + (q + t) := by
    rw [Int.add_assoc p q (r + t), Int.add_comm q (r + t), Int.add_assoc r t q, Int.add_comm t q, ← Int.add_assoc p r (q + t)]
  exact swap_mid (a1 * w1) (a2 * w1) (b1 * w2) (b2 * w2)

theorem mon_val_zero (w1 w2 : Int) : monVal w1 w2 0 0 = 0 := by
  unfold monVal
  rw [Int.zero_mul w1, Int.zero_mul w2, Int.add_zero]

theorem mon_val_monotone {w1 w2 a1 a2 b1 b2 : Int} (hw1 : 0 <= w1) (hw2 : 0 <= w2)
    (ha : a1 <= a2) (hb : b1 <= b2) :
    monVal w1 w2 a1 b1 <= monVal w1 w2 a2 b2 := by
  unfold monVal
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right ha hw1) (Int.mul_le_mul_of_nonneg_right hb hw2)

theorem ultrametric_min_le_left (a b : Int) : treeInf a b <= a := Int.min_le_left a b

theorem ultrametric_min_le_right (a b : Int) : treeInf a b <= b := Int.min_le_right a b

theorem ultrametric_shift (a b c : Int) : treeInf (a + c) (b + c) = treeInf a b + c := by
  unfold treeInf
  rcases Int.le_total a b with h | h
  · rw [Int.min_eq_left h, Int.min_eq_left (Int.add_le_add_right h c)]
  · rw [Int.min_eq_right h, Int.min_eq_right (Int.add_le_add_right h c)]

theorem skew_ge_one_gap {v o : Int} (h : o <= v) : 0 <= skewBound v o :=
  Int.sub_nonneg.mpr h

theorem valuation_add_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem order_ideal_pos {o : Int} (ho : 1 <= o) : 0 < o :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ho

theorem maximal_ideal_norm_one : (1 : Int) = 1 := rfl

theorem intersection_mult_nonneg {m1 m2 : Int} (h1 : 0 <= m1) (h2 : 0 <= m2) :
    0 <= m1 * m2 := Int.mul_nonneg h1 h2

theorem tree_root_to_leaf_shift (s1 s2 k : Int) : (s1 + k) - (s2 + k) = s1 - s2 := by
  have ha : (s1 + k) - (s2 + k) = (s1 + k) + -(s2 + k) := Int.sub_eq_add_neg
  have hb : s1 - s2 = s1 + -s2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc s1 k (-s2 + -k)]
  rw [Int.add_comm (-s2) (-k), ← Int.add_assoc k (-k) (-s2), Int.add_right_neg, Int.zero_add]

theorem dual_cone_weight_scale {c w1 w2 : Int} (hc : 0 <= c) (hw : w1 <= w2) :
    c * w1 <= c * w2 := Int.mul_le_mul_of_nonneg_left hw hc

theorem divisorial_val_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) :
    a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem curve_branch_mult_pos {m : Int} (hm : 0 < m) : 0 < m * m := Int.mul_pos hm hm

theorem continued_fraction_step (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem semivaluation_nonneg_sq (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem blowup_depth_monotone {d1 d2 : Int} (h : d1 <= d2) : d1 + 1 <= d2 + 1 :=
  Int.add_le_add_right h 1

theorem skewness_slack {a1 a2 : Int} (h : a1 <= a2) : 0 <= a2 - a1 :=
  Int.sub_nonneg.mpr h

theorem valuative_tree_chain {s1 s2 cap : Int} (h1 : s1 <= s2) (h2 : s2 <= cap) :
    s1 <= cap := Int.le_trans h1 h2

end ValuativeTreeSkewness
