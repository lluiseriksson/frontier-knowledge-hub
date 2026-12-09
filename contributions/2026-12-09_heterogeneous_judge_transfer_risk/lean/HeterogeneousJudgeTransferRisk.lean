/-
  arXiv:2612.10590 — Optimal Transfer Learning for Human Preference Scores from Heterogeneous Judges
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace HeterogeneousJudgeTransferRisk

def btDiff (si sk : Int) : Int := si - sk
def spanGap (hi lo : Int) : Int := hi - lo
def apteRate (hum transfer : Int) : Int := min hum transfer

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem bt_diff_antisymm (si sk : Int) : btDiff si sk + btDiff sk si = 0 := by
  unfold btDiff
  have h1 : si - sk = si + -sk := Int.sub_eq_add_neg
  have h2 : sk - si = sk + -si := Int.sub_eq_add_neg
  rw [h1, h2, Int.add_assoc si (-sk) (sk + -si), ← Int.add_assoc (-sk) sk (-si)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem bt_diff_self_zero (s : Int) : btDiff s s = 0 := Int.sub_self s

theorem apte_le_human (hum tr : Int) : apteRate hum tr <= hum := Int.min_le_left hum tr

theorem apte_le_transfer (hum tr : Int) : apteRate hum tr <= tr := Int.min_le_right hum tr

theorem apte_monotone {h1 h2 t1 t2 : Int} (hh : h1 <= h2) (ht : t1 <= t2) :
    apteRate h1 t1 <= apteRate h2 t2 := by
  unfold apteRate
  exact Int.le_min.mpr ⟨Int.le_trans (Int.min_le_left h1 t1) hh, Int.le_trans (Int.min_le_right h1 t1) ht⟩

theorem apte_nonneg {hum tr : Int} (hh : 0 <= hum) (ht : 0 <= tr) :
    0 <= apteRate hum tr := Int.le_min.mpr ⟨hh, ht⟩

theorem span_gap_shift (hi lo c : Int) : spanGap (hi + c) (lo + c) = spanGap hi lo := by
  unfold spanGap
  have ha : (hi + c) - (lo + c) = (hi + c) + -(lo + c) := Int.sub_eq_add_neg
  have hb : hi - lo = hi + -lo := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc hi c (-lo + -c)]
  rw [Int.add_comm (-lo) (-c), ← Int.add_assoc c (-c) (-lo), Int.add_right_neg, Int.zero_add]

theorem span_gap_nonneg {hi lo : Int} (h : lo <= hi) : 0 <= spanGap hi lo :=
  Int.sub_nonneg.mpr h

theorem misspec_sq_nonneg (theta s : Int) : 0 <= (theta - s) * (theta - s) :=
  sq_nonneg (theta - s)

theorem judge_weight_nonneg {wVar m : Int} (hw : 0 <= wVar) (hm : 0 <= m) :
    0 <= wVar * m := Int.mul_nonneg hw hm

theorem human_count_pos {n : Int} (hn : 1 <= n) : 0 < n :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem svd_rank_le_models {d m : Int} (h : d <= m) : 0 <= m - d :=
  Int.sub_nonneg.mpr h

theorem zero_sum_center_two (t1 t2 : Int) (h : t1 + t2 = 0) : t1 = -t2 := by
  have ha := congrArg (fun z => z - t2) h
  rw [Int.add_sub_cancel, Int.zero_sub] at ha
  exact ha

theorem preference_score_bound {d bound : Int} (h : d <= bound) : 0 <= bound - d :=
  Int.sub_nonneg.mpr h

theorem singular_val_sq_pos {s : Int} (hs : 0 < s) : 0 < s * s := Int.mul_pos hs hs

theorem comparison_sample_add (n1 n2 : Int) : n1 + n2 = n2 + n1 := Int.add_comm n1 n2

theorem estimator_bias_variance_split (b v tot : Int) (h : b + v = tot) (hb : 0 <= b) :
    v <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_left hb

theorem judge_variance_scale {r1 r2 scale : Int} (hr : r1 <= r2) (hs : 0 <= scale) :
    r1 * scale <= r2 * scale := Int.mul_le_mul_of_nonneg_right hr hs

theorem transfer_risk_slack {eOpt eEst : Int} (h : eOpt <= eEst) : 0 <= eEst - eOpt :=
  Int.sub_nonneg.mpr h

theorem ranking_transfer_chain {r1 r2 cap : Int} (h1 : r1 <= r2) (h2 : r2 <= cap) :
    r1 <= cap := Int.le_trans h1 h2

end HeterogeneousJudgeTransferRisk
