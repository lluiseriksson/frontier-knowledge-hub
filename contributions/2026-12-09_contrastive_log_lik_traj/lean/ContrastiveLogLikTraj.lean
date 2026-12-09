/-
  arXiv:2612.10386 — Position-Aware Machine-Generated Text Detection
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ContrastiveLogLikTraj

def rlpdClip (ell : Int) : Int := max 0 ell
def sepHingeLoss (delta cAi cHu : Int) : Int := max 0 (delta - (cAi - cHu))
def linearScoreNum (w d : Int) : Int := w * d

theorem rlpd_clip_nonneg (ell : Int) : 0 <= rlpdClip ell :=
  Int.le_max_left 0 ell

theorem rlpd_clip_ge_signed (ell : Int) : ell <= rlpdClip ell :=
  Int.le_max_right 0 ell

theorem sep_hinge_nonneg (delta cAi cHu : Int) : 0 <= sepHingeLoss delta cAi cHu :=
  Int.le_max_left 0 (delta - (cAi - cHu))

theorem sep_hinge_zero_margin {delta cAi cHu : Int} (h : delta <= cAi - cHu) :
    sepHingeLoss delta cAi cHu = 0 := by
  unfold sepHingeLoss
  have hle : delta - (cAi - cHu) <= 0 := by
    have ha := Int.add_le_add_right h (-(cAi - cHu))
    rw [Int.add_right_neg, ← Int.sub_eq_add_neg] at ha
    exact ha
  exact Int.max_eq_left hle

theorem traj_sum_additive (p1 p2 q1 q2 : Int) :
    (p1 - q1) + (p2 - q2) = (p1 + p2) - (q1 + q2) := by
  have s1 : p1 - q1 = p1 + -q1 := Int.sub_eq_add_neg
  have s2 : p2 - q2 = p2 + -q2 := Int.sub_eq_add_neg
  have s3 : (p1 + p2) - (q1 + q2) = (p1 + p2) + -(q1 + q2) := Int.sub_eq_add_neg
  rw [s1, s2, s3, Int.neg_add]
  rw [Int.add_assoc p1 (-q1) (p2 + -q2), Int.add_comm (-q1) (p2 + -q2)]
  rw [Int.add_assoc p2 (-q2) (-q1), ← Int.add_assoc p1 p2 (-q2 + -q1), Int.add_comm (-q2) (-q1)]

theorem position_weight_monotone {w d1 d2 : Int} (hw : 0 <= w) (hd : d1 <= d2) :
    linearScoreNum w d1 <= linearScoreNum w d2 :=
  Int.mul_le_mul_of_nonneg_left hd hw

theorem seq_len_pos {t : Int} (ht : 1 <= t) : 0 < t :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht

theorem prompt_contrast_shift (l1 l2 c : Int) : (l1 + c) - (l2 + c) = l1 - l2 := by
  have ha : (l1 + c) - (l2 + c) = (l1 + c) + -(l2 + c) := Int.sub_eq_add_neg
  have hb : l1 - l2 = l1 + -l2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc l1 c (-l2 + -c)]
  rw [Int.add_comm (-l2) (-c), ← Int.add_assoc c (-c) (-l2), Int.add_right_neg, Int.zero_add]

theorem fisher_proj_even (w : Int) : (-w) * (-w) = w * w := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem token_partition_split (pref suf tot : Int) (h : pref + suf = tot) (hs : 0 <= suf) :
    pref <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hs

theorem zero_divergence_token (w : Int) : w * 0 = 0 := Int.mul_zero w

theorem decoder_step_pos {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem prompt_gap_cancel (g : Int) : g + -g = 0 := Int.add_right_neg g

theorem trajectory_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem contrast_add_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem ai_human_gap_pos {ca ch : Int} (h : ch < ca) : 0 < ca - ch := Int.sub_pos.mpr h

theorem variance_denom_pos {s : Int} (hs : 1 <= s) : 0 < s * s := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hs
  exact Int.mul_pos hp hp

theorem likelihood_sum_pos {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem anchor_loss_nonneg {a1 a2 : Int} (h : a1 <= a2) : 0 <= a2 - a1 := Int.sub_nonneg.mpr h

theorem detection_margin_chain {d1 d2 cap : Int} (h1 : d1 <= d2) (h2 : d2 <= cap) :
    d1 <= cap := Int.le_trans h1 h2

end ContrastiveLogLikTraj
