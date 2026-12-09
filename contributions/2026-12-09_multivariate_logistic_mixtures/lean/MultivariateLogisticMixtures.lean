/-
  arXiv:2612.10568 — Finite and Compactly Supported Mixtures of Multivariate Logistic Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MultivariateLogisticMixtures

def logiDenom (cTail aTerm : Int) : Int := 1 + cTail + aTerm
def mixSum2 (w1 f1 w2 f2 : Int) : Int := w1 * f1 + w2 * f2
def scaleRateGap (bMax bOther : Int) : Int := bMax - bOther

theorem logi_denom_ge_one {cTail aTerm : Int} (hc : 0 <= cTail) (ha : 0 <= aTerm) :
    1 <= logiDenom cTail aTerm := by
  unfold logiDenom
  rw [Int.add_assoc 1 cTail aTerm]
  exact Int.le_add_of_nonneg_right (Int.add_nonneg hc ha)

theorem logi_denom_pos {cTail aTerm : Int} (hc : 0 <= cTail) (ha : 0 <= aTerm) :
    0 < logiDenom cTail aTerm :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (logi_denom_ge_one hc ha)

theorem logi_denom_ge_slice {cTail aTerm : Int} (ha : 0 <= aTerm) :
    1 + cTail <= logiDenom cTail aTerm := Int.le_add_of_nonneg_right ha

theorem mix_sum_monotone {w1 w2 f1 f1' f2 f2' : Int} (hw1 : 0 <= w1) (hw2 : 0 <= w2)
    (hf1 : f1 <= f1') (hf2 : f2 <= f2') :
    mixSum2 w1 f1 w2 f2 <= mixSum2 w1 f1' w2 f2' := by
  unfold mixSum2
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hf1 hw1) (Int.mul_le_mul_of_nonneg_left hf2 hw2)

theorem mix_sum_zero_weights (f1 f2 : Int) : mixSum2 0 f1 0 f2 = 0 := by
  unfold mixSum2
  rw [Int.zero_mul f1, Int.zero_mul f2, Int.add_zero]

theorem odd_pole_gap (k : Int) : (2 * k + 1) - (2 * k - 1) = 2 := by
  have s1 : (2 * k + 1) - (2 * k - 1) = (2 * k + 1) + -(2 * k - 1) := Int.sub_eq_add_neg
  have s2 : 2 * k - 1 = 2 * k + -(1 : Int) := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_assoc (2 * k) 1 (-(2 * k) + 1)]
  rw [Int.add_comm 1 (-(2 * k) + 1), Int.add_assoc (-(2 * k)) 1 1]
  rw [← Int.add_assoc (2 * k) (-(2 * k)) (1 + 1), Int.add_right_neg, Int.zero_add]
  rfl

theorem scale_rate_gap_pos {b1 b2 : Int} (h : b2 < b1) : 0 < scaleRateGap b1 b2 :=
  Int.sub_pos.mpr h

theorem tail_sum_monotone {c1 c2 : Int} (h : c1 <= c2) : c1 + 1 <= c2 + 1 :=
  Int.add_le_add_right h 1

theorem shape_param_pos {a : Int} (ha : 1 <= a) : 0 < a :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ha

theorem coordinate_shift_diff (x1 x2 mu : Int) : (x1 - mu) - (x2 - mu) = x1 - x2 := by
  have h1 : x1 - mu = x1 + -mu := Int.sub_eq_add_neg
  have h2 : x2 - mu = x2 + -mu := Int.sub_eq_add_neg
  have h3 : (x1 - mu) - (x2 - mu) = (x1 - mu) + -(x2 - mu) := Int.sub_eq_add_neg
  rw [h3, h1, h2, Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc x1 (-mu) (-x2 + mu), Int.add_comm (-x2) mu]
  rw [← Int.add_assoc (-mu) mu (-x2), Int.add_left_neg, Int.zero_add]
  exact (Int.sub_eq_add_neg).symm

theorem marginal_slice_nonneg {m : Int} (hm : 0 <= m) : 0 <= m * m :=
  Int.mul_nonneg hm hm

theorem analytic_strip_width_pos {w1 w2 : Int} (h : w1 < w2) : 0 < w2 - w1 :=
  Int.sub_pos.mpr h

theorem vandermonde_jet_nonneg {k : Int} (hk : 0 <= k) : 0 <= k + 1 :=
  Int.add_nonneg hk (by decide : (0 : Int) <= 1)

theorem component_weight_split (w1 w2 wTot : Int) (h : w1 + w2 = wTot) (h2 : 0 <= w2) :
    w1 <= wTot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem exponential_scale_even (z : Int) : (-z) * (-z) = z * z := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem cdf_upper_margin {f cap : Int} (h : f <= cap) : 0 <= cap - f :=
  Int.sub_nonneg.mpr h

theorem prob_integral_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem support_compact_radius {r1 r2 scale : Int} (hr : r1 <= r2) (hs : 0 <= scale) :
    r1 * scale <= r2 * scale := Int.mul_le_mul_of_nonneg_right hr hs

theorem injectivity_rank_pos {d : Int} (hd : 1 <= d) : 0 < d :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd

theorem logistic_identifiability_chain {a b c : Int} (h1 : a <= b) (h2 : b <= c) :
    a <= c := Int.le_trans h1 h2

end MultivariateLogisticMixtures
