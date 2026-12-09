/-
  arXiv:2612.10632 — DNMPL: Dual-Negative Multimodal Prompt Learning for Few-Shot OOD Detection
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace DualNegativeOodMargin

def denomPlus (zpp zpn : Int) : Int := zpp + zpn
def denomMinus (znp znn : Int) : Int := znp + znn
def energyGap (deltaPlus deltaVis : Int) : Int := deltaPlus + deltaVis

theorem denom_plus_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    0 <= denomPlus a b := Int.add_nonneg ha hb

theorem denom_minus_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    0 <= denomMinus a b := Int.add_nonneg ha hb

theorem denom_sum_monotone {dp dm : Int} (hdm : 0 <= dm) :
    dp <= dp + dm := Int.le_add_of_nonneg_right hdm

theorem rv_denom_ge_one {dp dm : Int} (_hdp : 0 < dp) (hdm : 0 <= dm) :
    dp <= dp + dm := Int.le_add_of_nonneg_right hdm

theorem visual_energy_denom_pos {dp dm : Int} (hdp : 0 < dp) (hdm : 0 <= dm) :
    0 < dp + dm := Int.lt_of_lt_of_le hdp (Int.le_add_of_nonneg_right hdm)

theorem energy_gap_monotone_left {d1 d2 dv : Int} (h : d1 <= d2) :
    energyGap d1 dv <= energyGap d2 dv := by
  unfold energyGap
  exact Int.add_le_add_right h dv

theorem energy_gap_monotone_right {dp v1 v2 : Int} (h : v1 <= v2) :
    energyGap dp v1 <= energyGap dp v2 := by
  unfold energyGap
  exact Int.add_le_add_left h dp

theorem energy_gap_nonneg {dp dv : Int} (hdp : 0 <= dp) (hdv : 0 <= dv) :
    0 <= energyGap dp dv := Int.add_nonneg hdp hdv

theorem id_ood_margin_identity (eIp eOp rO rI : Int) :
    (eIp - eOp) + (rO - rI) = (eIp + rO) - (eOp + rI) := by
  have h1 : eIp - eOp = eIp + -eOp := Int.sub_eq_add_neg
  have h2 : rO - rI = rO + -rI := Int.sub_eq_add_neg
  have h3 : (eIp + rO) - (eOp + rI) = (eIp + rO) + -(eOp + rI) := Int.sub_eq_add_neg
  rw [h1, h2, h3, Int.neg_add]
  rw [Int.add_assoc eIp (-eOp) (rO + -rI), Int.add_comm (-eOp) (rO + -rI)]
  rw [Int.add_assoc rO (-rI) (-eOp), Int.add_comm (-rI) (-eOp)]
  exact (Int.add_assoc eIp rO (-eOp + -rI)).symm

theorem batch_dev_zero_ortho (b : Int) : b - 0 = b := Int.sub_zero b

theorem batch_dev_nonneg {d b : Int} (h : d <= b) : 0 <= b - d := Int.sub_nonneg.mpr h

theorem logit_temp_scale_pos {s tau : Int} (hs : 0 < s) (ht : 0 < tau) :
    0 < s * tau := Int.mul_pos hs ht

theorem prompt_update_step (p eta g : Int) : (p + eta * g) - p = eta * g := by
  rw [Int.add_comm p (eta * g), Int.add_sub_cancel]

theorem ood_threshold_slack {score th : Int} (h : th <= score) : 0 <= score - th :=
  Int.sub_nonneg.mpr h

theorem cosine_dot_symm (z t : Int) : z * t = t * z := Int.mul_comm z t

theorem prompt_token_budget_monotone {m1 m2 c : Int} (hm : m1 <= m2) (hc : 0 <= c) :
    m1 * c <= m2 * c := Int.mul_le_mul_of_nonneg_right hm hc

theorem dual_branch_shift (l1 l2 off : Int) : (l1 + off) - (l2 + off) = l1 - l2 := by
  have ha : (l1 + off) - (l2 + off) = (l1 + off) + -(l2 + off) := Int.sub_eq_add_neg
  have hb : l1 - l2 = l1 + -l2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc l1 off (-l2 + -off)]
  rw [Int.add_comm (-l2) (-off), ← Int.add_assoc off (-off) (-l2), Int.add_right_neg, Int.zero_add]

theorem neg_vis_ratio_monotone {n1 n2 d : Int} (hn : n1 <= n2) (hd : 0 <= d) :
    n1 * d <= n2 * d := Int.mul_le_mul_of_nonneg_right hn hd

theorem fewshot_support_pos {k : Int} (hk : 1 <= k) : 0 < k :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hk

theorem dnmpl_ood_chain {m1 m2 cap : Int} (h1 : m1 <= m2) (h2 : m2 <= cap) :
    m1 <= cap := Int.le_trans h1 h2

end DualNegativeOodMargin
