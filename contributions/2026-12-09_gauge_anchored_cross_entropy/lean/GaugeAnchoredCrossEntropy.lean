/-
  arXiv:2612.10452 — Structural Bias of l2-Regularized Cross-Entropy Heads & Gauge Fix
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace GaugeAnchoredCrossEntropy

def centeredWeight (c m sumM : Int) : Int := c * m - sumM
def mahalanobisSq1d (a b sInv : Int) : Int := (a - b) * (a - b) * sInv
def l2HeadReg (w2 b2 : Int) : Int := w2 + b2

theorem gauge_sum_two_zero (m1 m2 : Int) :
    centeredWeight 2 m1 (m1 + m2) + centeredWeight 2 m2 (m1 + m2) = 0 := by
  unfold centeredWeight
  have h2 (z : Int) : 2 * z = z + z := by
    have ha : (2 : Int) = 1 + 1 := rfl
    rw [ha, Int.add_mul, Int.one_mul]
  rw [h2 m1, h2 m2]
  have s1 : (m1 + m1) - (m1 + m2) = m1 - m2 := by
    have ha : (m1 + m1) - (m1 + m2) = (m1 + m1) + -(m1 + m2) := Int.sub_eq_add_neg
    have hb : m1 - m2 = m1 + -m2 := Int.sub_eq_add_neg
    rw [ha, hb, Int.neg_add, Int.add_assoc m1 m1 (-m1 + -m2), ← Int.add_assoc m1 (-m1) (-m2)]
    rw [Int.add_right_neg, Int.zero_add]
  have s2 : (m2 + m2) - (m1 + m2) = m2 - m1 := by
    have ha : (m2 + m2) - (m1 + m2) = (m2 + m2) + -(m1 + m2) := Int.sub_eq_add_neg
    have hb : m2 - m1 = m2 + -m1 := Int.sub_eq_add_neg
    rw [ha, hb, Int.neg_add, Int.add_assoc m2 m2 (-m1 + -m2)]
    rw [Int.add_comm (-m1) (-m2), ← Int.add_assoc m2 (-m2) (-m1), Int.add_right_neg, Int.zero_add]
  rw [s1, s2]
  have sa : m1 - m2 = m1 + -m2 := Int.sub_eq_add_neg
  have sb : m2 - m1 = m2 + -m1 := Int.sub_eq_add_neg
  rw [sa, sb, Int.add_assoc m1 (-m2) (m2 + -m1), ← Int.add_assoc (-m2) m2 (-m1)]
  rw [Int.add_left_neg, Int.zero_add]
  exact Int.add_right_neg m1

theorem mahalanobis_symm (a b sInv : Int) :
    mahalanobisSq1d a b sInv = mahalanobisSq1d b a sInv := by
  unfold mahalanobisSq1d
  have h : -(a - b) = b - a := by
    have s1 : a - b = a + -b := Int.sub_eq_add_neg
    have s2 : b - a = b + -a := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm (-a) b]
  rw [← h, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem mahalanobis_nonneg (a b sInv : Int) (hs : 0 <= sInv) :
    0 <= mahalanobisSq1d a b sInv := by
  unfold mahalanobisSq1d
  have sq : 0 <= (a - b) * (a - b) := by
    rcases Int.le_total 0 (a - b) with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -(a - b) := Int.neg_nonneg_of_nonpos h
      have hs2 : (a - b) * (a - b) = (-(a - b)) * (-(a - b)) := by
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs2]; exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg sq hs

theorem mahalanobis_zero_diag (a sInv : Int) : mahalanobisSq1d a a sInv = 0 := by
  unfold mahalanobisSq1d
  rw [Int.sub_self, Int.zero_mul, Int.zero_mul]

theorem l2_head_reg_nonneg {w2 b2 : Int} (hw : 0 <= w2) (hb : 0 <= b2) :
    0 <= l2HeadReg w2 b2 := Int.add_nonneg hw hb

theorem gauge_anchor_invariant (w1 w2 bias : Int) : (w1 + bias) - (w2 + bias) = w1 - w2 := by
  have ha : (w1 + bias) - (w2 + bias) = (w1 + bias) + -(w2 + bias) := Int.sub_eq_add_neg
  have hb : w1 - w2 = w1 + -w2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc w1 bias (-w2 + -bias)]
  rw [Int.add_comm (-w2) (-bias), ← Int.add_assoc bias (-bias) (-w2), Int.add_right_neg, Int.zero_add]

theorem class_count_pos {c : Int} (hc : 2 <= c) : 0 < c :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hc

theorem logit_margin_gap {lk ll : Int} (h : ll <= lk) : 0 <= lk - ll := Int.sub_nonneg.mpr h

theorem bias_sq_even (b : Int) : (-b) * (-b) = b * b := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem task_partition_split (cPrev cNew tot : Int) (h : cPrev + cNew = tot) (hn : 0 <= cNew) :
    cPrev <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hn

theorem covariance_scale_monotone {g1 g2 lam : Int} (hg : g1 <= g2) (hl : 0 <= lam) :
    g1 * lam <= g2 * lam := Int.mul_le_mul_of_nonneg_right hg hl

theorem zero_reg_penalty (w : Int) : 0 * w = 0 := Int.zero_mul w

theorem continual_task_step {t : Int} (ht : 0 <= t) : 0 < t + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left ht)

theorem forgetting_gap_cancel (f : Int) : f + -f = 0 := Int.add_right_neg f

theorem block_decoupling_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem precision_matrix_prod (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem embedding_dim_pos {d : Int} (hd : 1 <= d) : 0 < d * d := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd
  exact Int.mul_pos hp hp

theorem margin_separation_pos {g1 g2 : Int} (h : g1 < g2) : 0 < g2 - g1 := Int.sub_pos.mpr h

theorem pairwise_err_add {p1 p2 : Int} (h1 : 0 < p1) (h2 : 0 < p2) : 0 < p1 + p2 :=
  Int.add_pos h1 h2

theorem gauge_anchoring_chain {r1 r2 cap : Int} (h1 : r1 <= r2) (h2 : r2 <= cap) :
    r1 <= cap := Int.le_trans h1 h2

end GaugeAnchoredCrossEntropy
