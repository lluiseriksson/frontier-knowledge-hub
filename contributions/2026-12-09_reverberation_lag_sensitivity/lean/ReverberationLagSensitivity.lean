/-
  arXiv:2612.10467 — The SNU-Penn Collaboration I: Reverberation-Mapping Lag Sensitivity
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ReverberationLagSensitivity

def anovaTermSq (t barT : Int) : Int := (t - barT) * (t - barT)
def logBayesDiff (zi zj : Int) : Int := zi - zj
def symmMixNum (d s2 : Int) : Int := ((-d) * ((-d) * (-d)) + 3 * (-d) * s2) + (d * (d * d) + 3 * d * s2)

theorem anova_term_sq_nonneg (t barT : Int) : 0 <= anovaTermSq t barT := by
  unfold anovaTermSq
  rcases Int.le_total 0 (t - barT) with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -(t - barT) := Int.neg_nonneg_of_nonpos h
    have hs : (t - barT) * (t - barT) = (-(t - barT)) * (-(t - barT)) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs]; exact Int.mul_nonneg hn hn

theorem zero_sensitivity_on_mean (barT : Int) : anovaTermSq barT barT = 0 := by
  unfold anovaTermSq
  rw [Int.sub_self, Int.zero_mul]

theorem bayes_evidence_antisymm (zi zj : Int) :
    logBayesDiff zi zj + logBayesDiff zj zi = 0 := by
  unfold logBayesDiff
  have s1 : zi - zj = zi + -zj := Int.sub_eq_add_neg
  have s2 : zj - zi = zj + -zi := Int.sub_eq_add_neg
  rw [s1, s2, Int.add_assoc zi (-zj) (zj + -zi), ← Int.add_assoc (-zj) zj (-zi)]
  rw [Int.add_left_neg, Int.zero_add]
  exact Int.add_right_neg zi

theorem bayes_evidence_cocycle (z1 z2 z3 : Int) :
    logBayesDiff z1 z2 + logBayesDiff z2 z3 = logBayesDiff z1 z3 := by
  unfold logBayesDiff
  have s1 : z1 - z2 = z1 + -z2 := Int.sub_eq_add_neg
  have s2 : z2 - z3 = z2 + -z3 := Int.sub_eq_add_neg
  have s3 : z1 - z3 = z1 + -z3 := Int.sub_eq_add_neg
  rw [s1, s2, s3, Int.add_assoc z1 (-z2) (z2 + -z3), ← Int.add_assoc (-z2) z2 (-z3)]
  rw [Int.add_left_neg, Int.zero_add]

theorem symm_mixture_skewness_zero (d s2 : Int) : symmMixNum d s2 = 0 := by
  unfold symmMixNum
  have h1 : (-d) * ((-d) * (-d)) = -(d * (d * d)) := by
    rw [Int.neg_mul d (-d), Int.mul_neg d d, Int.neg_neg, Int.neg_mul d (d * d)]
  have h2 : 3 * (-d) * s2 = -(3 * d * s2) := by
    rw [Int.mul_neg 3 d, Int.neg_mul (3 * d) s2]
  rw [h1, h2]
  rw [Int.add_assoc (-(d * (d * d))) (-(3 * d * s2)) (d * (d * d) + 3 * d * s2)]
  rw [Int.add_comm (d * (d * d)) (3 * d * s2)]
  rw [← Int.add_assoc (-(3 * d * s2)) (3 * d * s2) (d * (d * d)), Int.add_left_neg, Int.zero_add]
  exact Int.add_left_neg (d * (d * d))

theorem lag_sample_count_pos : 0 < (15 : Int) := by decide

theorem model_count_pos {m : Int} (hm : 1 <= m) : 0 < m :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hm

theorem lag_baseline_shift (t1 t2 b : Int) : (t1 + b) - (t2 + b) = t1 - t2 := by
  have ha : (t1 + b) - (t2 + b) = (t1 + b) + -(t2 + b) := Int.sub_eq_add_neg
  have hb : t1 - t2 = t1 + -t2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc t1 b (-t2 + -b)]
  rw [Int.add_comm (-t2) (-b), ← Int.add_assoc b (-b) (-t2), Int.add_right_neg, Int.zero_add]

theorem continuum_var_even (c : Int) : (-c) * (-c) = c * c := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem sensitivity_split (sc st tot : Int) (h : sc + st = tot) (hst : 0 <= st) : sc <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hst

theorem transfer_weight_scale {w1 w2 f : Int} (hw : w1 <= w2) (hf : 0 <= f) :
    w1 * f <= w2 * f := Int.mul_le_mul_of_nonneg_right hw hf

theorem zero_lag_response (a : Int) : 0 * a = 0 := Int.zero_mul a

theorem dataset_count_step {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem cadence_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem epoch_add_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem continuum_cancel_zero (x : Int) : x + -x = 0 := Int.add_right_neg x

theorem variance_denom_pos {v : Int} (hv : 1 <= v) : 0 < v * v := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hv
  exact Int.mul_pos hp hp

theorem evidence_gap_pos {e1 e2 : Int} (h : e1 < e2) : 0 < e2 - e1 := Int.sub_pos.mpr h

theorem likelihood_add_pos {l1 l2 : Int} (h1 : 0 < l1) (h2 : 0 < l2) : 0 < l1 + l2 :=
  Int.add_pos h1 h2

theorem reverberation_chain {s1 s2 cap : Int} (h1 : s1 <= s2) (h2 : s2 <= cap) :
    s1 <= cap := Int.le_trans h1 h2

end ReverberationLagSensitivity
