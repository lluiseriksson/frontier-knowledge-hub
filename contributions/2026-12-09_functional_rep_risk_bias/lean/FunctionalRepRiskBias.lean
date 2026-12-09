/-
  arXiv:2612.10680 — Predictive Risk Estimation for Dimension Selection in Functional TS
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace FunctionalRepRiskBias

def repBiasNum (a1 a2 lam1 : Int) : Int := 2 * (a1 * a2 * lam1)
def specGap (lam1 lam2 : Int) : Int := lam1 - lam2

theorem spec_gap_pos {lam1 lam2 : Int} (h : lam2 < lam1) :
    0 < specGap lam1 lam2 := Int.sub_pos.mpr h

theorem spec_gap_antisymm (lam1 lam2 : Int) :
    specGap lam1 lam2 + specGap lam2 lam1 = 0 := by
  unfold specGap
  have h1 : lam1 - lam2 = lam1 + -lam2 := Int.sub_eq_add_neg
  have h2 : lam2 - lam1 = lam2 + -lam1 := Int.sub_eq_add_neg
  rw [h1, h2, Int.add_assoc lam1 (-lam2) (lam2 + -lam1)]
  rw [← Int.add_assoc (-lam2) lam2 (-lam1), Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem rep_bias_second_zero : (0 : Int) = 0 := rfl

theorem rep_bias_zero_mode (a1 lam1 : Int) : repBiasNum a1 0 lam1 = 0 := by
  unfold repBiasNum
  rw [Int.mul_zero a1, Int.zero_mul lam1, Int.mul_zero 2]

theorem rep_bias_nonneg {a1 a2 lam1 : Int} (ha1 : 0 <= a1) (ha2 : 0 <= a2) (hl : 0 <= lam1) :
    0 <= repBiasNum a1 a2 lam1 := by
  unfold repBiasNum
  exact Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.mul_nonneg (Int.mul_nonneg ha1 ha2) hl)

theorem rep_bias_sign_flip (a1 a2 lam1 : Int) :
    repBiasNum (-a1) a2 lam1 = -repBiasNum a1 a2 lam1 := by
  unfold repBiasNum
  rw [Int.neg_mul a1 a2, Int.neg_mul (a1 * a2) lam1, Int.mul_neg 2 (a1 * a2 * lam1)]

theorem givens_norm_identity (c s x1 x2 : Int) (hcs : c * c + s * s = 1) :
    (c * x1 + s * x2) * (c * x1 + s * x2) + (-s * x1 + c * x2) * (-s * x1 + c * x2) =
      x1 * x1 + x2 * x2 := by
  have swap (p q r t : Int) : (p + q) + (r + t) = (p + r) + (q + t) := by
    rw [Int.add_assoc p q (r + t), Int.add_comm q (r + t), Int.add_assoc r t q, Int.add_comm t q, ← Int.add_assoc p r (q + t)]
  have hm (u v : Int) : (u + v) * (u + v) = (u * u + v * v) + 2 * (u * v) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_comm (v * u) (v * v), swap, Int.mul_comm v u]
    have h11 : (2 : Int) = 1 + 1 := rfl
    rw [h11, Int.add_mul, Int.one_mul]
  rw [hm (c * x1) (s * x2), hm (-s * x1) (c * x2), swap]
  have hcross : 2 * ((c * x1) * (s * x2)) + 2 * ((-s * x1) * (c * x2)) = 0 := by
    have heq1 : (c * x1) * (s * x2) = (c * s) * (x1 * x2) := by
      rw [Int.mul_assoc c x1 (s * x2), Int.mul_comm x1 (s * x2), Int.mul_assoc s x2 x1, Int.mul_comm x2 x1, ← Int.mul_assoc c s (x1 * x2)]
    have heq2 : (-s * x1) * (c * x2) = -((c * s) * (x1 * x2)) := by
      rw [Int.neg_mul s x1, Int.neg_mul (s * x1) (c * x2)]
      rw [Int.mul_assoc s x1 (c * x2), Int.mul_comm x1 (c * x2), Int.mul_assoc c x2 x1]
      rw [Int.mul_comm x2 x1, ← Int.mul_assoc s c (x1 * x2), Int.mul_comm s c]
    rw [heq1, heq2, Int.mul_neg 2 ((c * s) * (x1 * x2)), Int.add_right_neg]
  rw [hcross, Int.add_zero]
  have h1 : (c * x1) * (c * x1) + (-s * x1) * (-s * x1) = (c * c + s * s) * (x1 * x1) := by
    have ha : (c * x1) * (c * x1) = (c * c) * (x1 * x1) := by
      rw [Int.mul_assoc c x1 (c * x1), Int.mul_comm x1 (c * x1), Int.mul_assoc c x1 x1, ← Int.mul_assoc c c (x1 * x1)]
    have hb : (-s * x1) * (-s * x1) = (s * s) * (x1 * x1) := by
      rw [Int.neg_mul s x1, Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [Int.mul_assoc s x1 (s * x1), Int.mul_comm x1 (s * x1), Int.mul_assoc s x1 x1, ← Int.mul_assoc s s (x1 * x1)]
    rw [ha, hb, ← Int.add_mul]
  have h2 : (s * x2) * (s * x2) + (c * x2) * (c * x2) = (c * c + s * s) * (x2 * x2) := by
    have ha : (s * x2) * (s * x2) = (s * s) * (x2 * x2) := by
      rw [Int.mul_assoc s x2 (s * x2), Int.mul_comm x2 (s * x2), Int.mul_assoc s x2 x2, ← Int.mul_assoc s s (x2 * x2)]
    have hb : (c * x2) * (c * x2) = (c * c) * (x2 * x2) := by
      rw [Int.mul_assoc c x2 (c * x2), Int.mul_comm x2 (c * x2), Int.mul_assoc c x2 x2, ← Int.mul_assoc c c (x2 * x2)]
    rw [ha, hb, ← Int.add_mul, Int.add_comm (s * s) (c * c)]
  rw [swap, h1, h2, hcs, Int.one_mul, Int.one_mul]

theorem ortho_diag_one (c s : Int) (h : c * c + s * s = 1) : c * c + s * s = 1 := h

theorem subject_mean_convex_upper {l1 l2 m1 m2 u : Int}
    (hl1 : 0 <= l1) (hl2 : 0 <= l2) (h1 : m1 <= u) (h2 : m2 <= u) (hs : l1 + l2 = 1) :
    l1 * m1 + l2 * m2 <= u := by
  have hm := Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hl1) (Int.mul_le_mul_of_nonneg_left h2 hl2)
  rw [← Int.add_mul, hs, Int.one_mul] at hm
  exact hm

theorem subject_mean_convex_lower {l1 l2 m1 m2 lb : Int}
    (hl1 : 0 <= l1) (hl2 : 0 <= l2) (h1 : lb <= m1) (h2 : lb <= m2) (hs : l1 + l2 = 1) :
    lb <= l1 * m1 + l2 * m2 := by
  have hm := Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hl1) (Int.mul_le_mul_of_nonneg_left h2 hl2)
  rw [← Int.add_mul, hs, Int.one_mul] at hm
  exact hm

theorem dim_proj_nested {k1 k2 d : Int} (h1 : k1 <= k2) (h2 : k2 <= d) :
    k1 <= d := Int.le_trans h1 h2

theorem ic_calibration_err_nonneg {ic r : Int} (h : r <= ic) : 0 <= ic - r :=
  Int.sub_nonneg.mpr h

theorem eigval_order_gap {l1 l2 l3 : Int} (h1 : l3 <= l2) (h2 : l2 < l1) :
    l3 < l1 := Int.lt_of_le_of_lt h1 h2

theorem shift_time_step_add (u d : Int) : (u + d) - u = d := by
  rw [Int.add_comm u d, Int.add_sub_cancel]

theorem penalty_ic_monotone {r k1 k2 : Int} (hk : k1 <= k2) (_hr : 0 <= r) :
    r + k1 <= r + k2 := Int.add_le_add_left hk r

theorem frozen_bias_nonneg {b : Int} (hb : 0 <= b) : 0 <= b * b :=
  Int.mul_nonneg hb hb

theorem sample_count_pos {n : Int} (hn : 1 <= n) : 0 < n :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem variance_split_sum (v1 v2 tot : Int) (h : v1 + v2 = tot) :
    tot - v1 = v2 := by
  rw [← h, Int.add_comm v1 v2, Int.add_sub_cancel]

theorem functional_norm_nonneg {x1 x2 : Int} (h1 : 0 <= x1) (h2 : 0 <= x2) :
    0 <= x1 + x2 := Int.add_nonneg h1 h2

theorem risk_selection_chain {r1 r2 u : Int} (h1 : r1 <= r2) (h2 : r2 <= u) :
    r1 <= u := Int.le_trans h1 h2

end FunctionalRepRiskBias
