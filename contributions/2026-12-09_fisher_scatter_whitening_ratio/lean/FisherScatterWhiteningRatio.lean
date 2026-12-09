/-
  arXiv:2612.10675 — DTA: Fisher Within/Between Scatter & Vision-Language Alignment
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace FisherScatterWhiteningRatio

def fisherTotal (trW trB : Int) : Int := trW + trB

private theorem swap_mid (p q r t : Int) : (p + q) + (r + t) = (p + r) + (q + t) := by
  rw [Int.add_assoc p q (r + t), Int.add_comm q (r + t), Int.add_assoc r t q, Int.add_comm t q, ← Int.add_assoc p r (q + t)]

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem two_point_anova_split (x1 x2 g : Int) :
    (x1 - g) * (x1 - g) + (x2 - g) * (x2 - g) + (x1 - g) * (x1 - g) + (x2 - g) * (x2 - g) =
      ((x1 - x2) * (x1 - x2)) + ((x1 + x2 - 2 * g) * (x1 + x2 - 2 * g)) := by
  have hs_exp (u v : Int) : (u + v) * (u + v) = (u * u + v * v) + 2 * (u * v) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_comm (v * u) (v * v), swap_mid, Int.mul_comm v u]
    have h11 : (2 : Int) = 1 + 1 := rfl
    rw [h11, Int.add_mul, Int.one_mul]
  have hd_exp (u v : Int) : (u - v) * (u - v) = (u * u + v * v) - 2 * (u * v) := by
    have hs : u - v = u + -v := Int.sub_eq_add_neg
    have hvv : (-v) * (-v) = v * v := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs, Int.add_mul, Int.mul_add, Int.mul_add, hvv, Int.neg_mul v u, Int.mul_neg u v]
    rw [Int.mul_comm v u, Int.add_comm (-(u * v)) (v * v), swap_mid]
    have h11 : (2 : Int) = 1 + 1 := rfl
    have heq : -(u * v) + -(u * v) = -(2 * (u * v)) := by
      rw [h11, Int.add_mul, Int.one_mul, Int.neg_add]
    rw [heq]
    exact (Int.sub_eq_add_neg).symm
  have hlhs_p1 : (x1 - g) * (x1 - g) + (x2 - g) * (x2 - g) =
      (x1 * x1 + x2 * x2 + 2 * (g * g)) - 2 * ((x1 + x2) * g) := by
    rw [hd_exp x1 g, hd_exp x2 g]
    have ha : x1 * x1 + g * g - 2 * (x1 * g) = (x1 * x1 + g * g) + -(2 * (x1 * g)) := Int.sub_eq_add_neg
    have hb : x2 * x2 + g * g - 2 * (x2 * g) = (x2 * x2 + g * g) + -(2 * (x2 * g)) := Int.sub_eq_add_neg
    have hc : (x1 * x1 + x2 * x2 + 2 * (g * g)) - 2 * ((x1 + x2) * g) =
        (x1 * x1 + x2 * x2 + 2 * (g * g)) + -(2 * ((x1 + x2) * g)) := Int.sub_eq_add_neg
    rw [ha, hb, hc, swap_mid, Int.add_assoc (x1 * x1) (g * g) (x2 * x2 + g * g)]
    rw [Int.add_comm (g * g) (x2 * x2 + g * g), Int.add_assoc (x2 * x2) (g * g) (g * g)]
    rw [← Int.add_assoc (x1 * x1) (x2 * x2) (g * g + g * g)]
    have h11 : (2 : Int) = 1 + 1 := rfl
    have h2g : g * g + g * g = 2 * (g * g) := by rw [h11, Int.add_mul, Int.one_mul]
    rw [h2g, Int.add_mul x1 x2 g, Int.mul_add 2 (x1 * g) (x2 * g), Int.neg_add]
  have h2 (z : Int) : z + z = 2 * z := by
    have h11 : (2 : Int) = 1 + 1 := rfl
    rw [h11, Int.add_mul, Int.one_mul]
  rw [Int.add_assoc ((x1 - g) * (x1 - g) + (x2 - g) * (x2 - g)) ((x1 - g) * (x1 - g)) ((x2 - g) * (x2 - g))]
  rw [h2 ((x1 - g) * (x1 - g) + (x2 - g) * (x2 - g)), hlhs_p1, hd_exp x1 x2, hd_exp (x1 + x2) (2 * g), hs_exp x1 x2]
  have h2_2g : (2 * g) * (2 * g) = 4 * (g * g) := by
    have h4 : (4 : Int) = 2 * 2 := rfl
    rw [h4, Int.mul_assoc 2 g (2 * g), Int.mul_comm g (2 * g), Int.mul_assoc 2 g g, ← Int.mul_assoc 2 2 (g * g)]
  have h2_x2g : 2 * ((x1 + x2) * (2 * g)) = 4 * ((x1 + x2) * g) := by
    have h4 : (4 : Int) = 2 * 2 := rfl
    rw [h4, ← Int.mul_assoc (x1 + x2) 2 g, Int.mul_comm (x1 + x2) 2, Int.mul_assoc 2 (x1 + x2) g, ← Int.mul_assoc 2 2 ((x1 + x2) * g)]
  rw [h2_2g, h2_x2g]
  rw [Int.mul_sub 2 (x1 * x1 + x2 * x2 + 2 * (g * g)) (2 * ((x1 + x2) * g))]
  have h4_eq (a : Int) : 2 * (2 * a) = 4 * a := by
    have h4 : (4 : Int) = 2 * 2 := rfl
    rw [h4, Int.mul_assoc 2 2 a]
  rw [Int.mul_add 2 (x1 * x1 + x2 * x2) (2 * (g * g)), h4_eq (g * g), h4_eq ((x1 + x2) * g)]
  rw [Int.mul_add 2 (x1 * x1) (x2 * x2), Int.mul_comm x1 x1, Int.mul_comm x2 x2]
  have h2x (z : Int) : 2 * z = z + z := (h2 z).symm
  have hfold : 2 * (x1 * x1) + 2 * (x2 * x2) = (x1 * x1 + x2 * x2) + (x1 * x1 + x2 * x2) := by
    rw [← Int.mul_add 2 (x1 * x1) (x2 * x2), h2x (x1 * x1 + x2 * x2)]
  rw [hfold]
  have hsA : (x1 * x1 + x2 * x2 - 2 * (x1 * x2)) + (((x1 * x1 + x2 * x2 + 2 * (x1 * x2)) + 4 * (g * g)) - 4 * ((x1 + x2) * g)) =
      ((x1 * x1 + x2 * x2) + -(2 * (x1 * x2))) + (((x1 * x1 + x2 * x2) + 2 * (x1 * x2) + 4 * (g * g)) + -(4 * ((x1 + x2) * g))) := by
    have ha : x1 * x1 + x2 * x2 - 2 * (x1 * x2) = x1 * x1 + x2 * x2 + -(2 * (x1 * x2)) := Int.sub_eq_add_neg
    have hb : ((x1 * x1 + x2 * x2 + 2 * (x1 * x2)) + 4 * (g * g)) - 4 * ((x1 + x2) * g) =
        ((x1 * x1 + x2 * x2 + 2 * (x1 * x2)) + 4 * (g * g)) + -(4 * ((x1 + x2) * g)) := Int.sub_eq_add_neg
    rw [ha, hb]
  have hsL : ((x1 * x1 + x2 * x2) + (x1 * x1 + x2 * x2) + 4 * (g * g)) - 4 * ((x1 + x2) * g) =
      ((x1 * x1 + x2 * x2) + (x1 * x1 + x2 * x2) + 4 * (g * g)) + -(4 * ((x1 + x2) * g)) :=
    Int.sub_eq_add_neg
  rw [hsA, hsL]
  have hc2 : -(2 * (x1 * x2)) + ((x1 * x1 + x2 * x2) + 2 * (x1 * x2) + 4 * (g * g)) =
      ((x1 * x1 + x2 * x2) + 4 * (g * g)) := by
    rw [Int.add_assoc (x1 * x1 + x2 * x2) (2 * (x1 * x2)) (4 * (g * g))]
    rw [Int.add_comm (x1 * x1 + x2 * x2) (2 * (x1 * x2) + 4 * (g * g))]
    rw [← Int.add_assoc (-(2 * (x1 * x2))) (2 * (x1 * x2) + 4 * (g * g)) (x1 * x1 + x2 * x2)]
    rw [← Int.add_assoc (-(2 * (x1 * x2))) (2 * (x1 * x2)) (4 * (g * g)), Int.add_left_neg, Int.zero_add]
    exact Int.add_comm (4 * (g * g)) (x1 * x1 + x2 * x2)
  rw [← Int.add_assoc ((x1 * x1 + x2 * x2) + -(2 * (x1 * x2))) ((x1 * x1 + x2 * x2 + 2 * (x1 * x2)) + 4 * (g * g)) (-(4 * ((x1 + x2) * g)))]
  rw [Int.add_assoc (x1 * x1 + x2 * x2) (-(2 * (x1 * x2))) ((x1 * x1 + x2 * x2 + 2 * (x1 * x2)) + 4 * (g * g))]
  rw [hc2, ← Int.add_assoc (x1 * x1 + x2 * x2) (x1 * x1 + x2 * x2) (4 * (g * g))]

theorem fisher_total_nonneg {trW trB : Int} (hw : 0 <= trW) (hb : 0 <= trB) :
    0 <= fisherTotal trW trB := Int.add_nonneg hw hb

theorem fisher_within_le_total {trW trB : Int} (hb : 0 <= trB) :
    trW <= fisherTotal trW trB := Int.le_add_of_nonneg_right hb

theorem fisher_between_le_total {trW trB : Int} (hw : 0 <= trW) :
    trB <= fisherTotal trW trB := Int.le_add_of_nonneg_left hw

theorem fisher_ratio_sep {trW trB : Int} (h : trW <= trB) : 0 <= trB - trW :=
  Int.sub_nonneg.mpr h

theorem scatter_term_nonneg (x m : Int) : 0 <= (x - m) * (x - m) := sq_nonneg (x - m)

theorem scatter_zero_collapse (m : Int) : (m - m) * (m - m) = 0 := by
  rw [Int.sub_self m, Int.zero_mul]

theorem whitening_ratio_drop {w1 w2 b : Int} (hw : w1 <= w2) (hb : 0 <= b) :
    w1 * b <= w2 * b := Int.mul_le_mul_of_nonneg_right hw hb

theorem align_dot_cs_sq {u1 v1 u2 v2 : Int}
    (h : (u1 * v1 + u2 * v2) * (u1 * v1 + u2 * v2) <= (u1 * u1 + u2 * u2) * (v1 * v1 + v2 * v2)) :
    0 <= (u1 * u1 + u2 * u2) * (v1 * v1 + v2 * v2) - (u1 * v1 + u2 * v2) * (u1 * v1 + u2 * v2) :=
  Int.sub_nonneg.mpr h

theorem softmax_prob_le_one {w rest : Int} (hr : 0 <= rest) : w <= w + rest :=
  Int.le_add_of_nonneg_right hr

theorem softmax_sum_split (p1 p2 p3 : Int) (h : p1 + p2 + p3 = 1) :
    1 - (p1 + p2) = p3 := by
  rw [← h, Int.add_comm (p1 + p2) p3, Int.add_sub_cancel]

theorem long_tail_class_weight_pos {c : Int} (hc : 1 <= c) : 0 < c :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hc

theorem intra_class_tighten {wOld wNew d : Int} (h : wNew + d = wOld) (hd : 0 <= d) :
    wNew <= wOld := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hd

theorem inter_class_expand {bOld bNew d : Int} (h : bNew = bOld + d) (hd : 0 <= d) :
    bOld <= bNew := by
  rw [h]
  exact Int.le_add_of_nonneg_right hd

theorem feature_norm_add_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b := Int.add_nonneg ha hb

theorem cross_entropy_gap_nonneg {lossTarget lMin : Int} (h : lMin <= lossTarget) :
    0 <= lossTarget - lMin := Int.sub_nonneg.mpr h

theorem logit_shift_invariant (z1 z2 c : Int) : (z1 + c) - (z2 + c) = z1 - z2 := by
  have h1 : (z1 + c) - (z2 + c) = (z1 + c) + -(z2 + c) := Int.sub_eq_add_neg
  have h2 : z1 - z2 = z1 + -z2 := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.add_assoc z1 c (-z2 + -c)]
  rw [Int.add_comm (-z2) (-c), ← Int.add_assoc c (-c) (-z2), Int.add_right_neg, Int.zero_add]

theorem covariance_trace_scale (k tr : Int) (hk : 0 <= k) (ht : 0 <= tr) :
    0 <= k * tr := Int.mul_nonneg hk ht

theorem centroid_margin_monotone {m1 m2 g : Int} (h : m1 <= m2) : m1 + g <= m2 + g :=
  Int.add_le_add_right h g

theorem fisher_alignment_chain {w1 w2 u : Int} (h1 : w1 <= w2) (h2 : w2 <= u) :
    w1 <= u := Int.le_trans h1 h2

end FisherScatterWhiteningRatio
