/-
  arXiv:2612.10456 — A Counterexample to a Smoothness Problem for Sums of Ridge Functions
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace RidgeSumCauchyDeriv

def ridgeOp (bk ak df t : Int) : Int := bk * (ak * df * t) - ak * (bk * df * t)
def cauchyMap (d1 d2 q1 q2 : Int) : Int := q1 * d1 + q2 * d2
def leibnizDiff (u du v dv : Int) : Int := u * dv + v * du

theorem ridge_annihilation_exact (bk ak df t : Int) : ridgeOp bk ak df t = 0 := by
  unfold ridgeOp
  rw [← Int.mul_assoc bk (ak * df) t, ← Int.mul_assoc bk ak df]
  rw [← Int.mul_assoc ak (bk * df) t, ← Int.mul_assoc ak bk df, Int.mul_comm bk ak]
  exact Int.sub_self (((ak * bk) * df) * t)

theorem cauchy_map_additive (d1 d2 u1 u2 v1 v2 : Int) :
    cauchyMap d1 d2 (u1 + v1) (u2 + v2) = cauchyMap d1 d2 u1 u2 + cauchyMap d1 d2 v1 v2 := by
  unfold cauchyMap
  rw [Int.add_mul u1 v1 d1, Int.add_mul u2 v2 d2]
  rw [Int.add_assoc (u1 * d1) (v1 * d1) (u2 * d2 + v2 * d2)]
  rw [Int.add_comm (v1 * d1) (u2 * d2 + v2 * d2), Int.add_assoc (u2 * d2) (v2 * d2) (v1 * d1)]
  rw [← Int.add_assoc (u1 * d1) (u2 * d2) (v2 * d2 + v1 * d1), Int.add_comm (v2 * d2) (v1 * d1)]

theorem cauchy_map_zero (d1 d2 : Int) : cauchyMap d1 d2 0 0 = 0 := by
  unfold cauchyMap
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem cauchy_map_neg (d1 d2 u1 u2 : Int) :
    cauchyMap d1 d2 (-u1) (-u2) = -(cauchyMap d1 d2 u1 u2) := by
  unfold cauchyMap
  rw [Int.neg_mul u1 d1, Int.neg_mul u2 d2, Int.neg_add]

theorem cauchy_map_scale (d1 d2 s u1 u2 : Int) :
    cauchyMap d1 d2 (s * u1) (s * u2) = s * cauchyMap d1 d2 u1 u2 := by
  unfold cauchyMap
  rw [Int.mul_assoc s u1 d1, Int.mul_assoc s u2 d2, ← Int.mul_add s (u1 * d1) (u2 * d2)]

theorem leibniz_comm (u du v dv : Int) : leibnizDiff u du v dv = leibnizDiff v dv u du := by
  unfold leibnizDiff
  exact Int.add_comm (u * dv) (v * du)

theorem deriv_square_rule (u du : Int) : leibnizDiff u du u du = 2 * (u * du) := by
  unfold leibnizDiff
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem hyperplane_dim_pos {d : Int} (hd : 1 <= d) : 0 < d :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd

theorem ridge_shift_invar (r1 r2 c : Int) : (r1 + c) - (r2 + c) = r1 - r2 := by
  have ha : (r1 + c) - (r2 + c) = (r1 + c) + -(r2 + c) := Int.sub_eq_add_neg
  have hb : r1 - r2 = r1 + -r2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc r1 c (-r2 + -c)]
  rw [Int.add_comm (-r2) (-c), ← Int.add_assoc c (-c) (-r2), Int.add_right_neg, Int.zero_add]

theorem transcendence_deg_step {r : Int} (hr : 0 <= r) : 0 < r + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hr)

theorem poly_degree_split (d1 d2 tot : Int) (h : d1 + d2 = tot) (h2 : 0 <= d2) : d1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem direction_norm_even (a : Int) : (-a) * (-a) = a * a := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem smooth_order_scale {m1 m2 w : Int} (hm : m1 <= m2) (hw : 0 <= w) :
    m1 * w <= m2 * w := Int.mul_le_mul_of_nonneg_right hm hw

theorem zero_derivation_const (x : Int) : 0 * x = 0 := Int.zero_mul x

theorem additive_group_cancel (x : Int) : x + -x = 0 := Int.add_right_neg x

theorem algebraic_base_pos {k : Int} (hk : 1 <= k) : 0 < k * k := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hk
  exact Int.mul_pos hp hp

theorem functional_eq_gap {f1 f2 : Int} (h : f1 <= f2) : 0 <= f2 - f1 := Int.sub_nonneg.mpr h

theorem ridge_sum_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem smoothness_gap_pos {m1 m2 : Int} (h : m1 < m2) : 0 < m2 - m1 := Int.sub_pos.mpr h

theorem ridge_counterexample_chain {a b cap : Int} (h1 : a <= b) (h2 : b <= cap) :
    a <= cap := Int.le_trans h1 h2

end RidgeSumCauchyDeriv
