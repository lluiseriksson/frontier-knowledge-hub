-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace SoftBellmanEvQLearning

def bellmanBackup (r gamNum gamDen v : Int) : Int := gamDen * r + gamNum * v

theorem bellman_gap_factorization (r gamNum gamDen v1 v2 : Int) :
    bellmanBackup r gamNum gamDen v1 - bellmanBackup r gamNum gamDen v2 =
      gamNum * (v1 - v2) := by
  unfold bellmanBackup
  rw [Int.sub_eq_add_neg, Int.neg_add,
    Int.add_assoc (gamDen * r) (gamNum * v1) (-(gamDen * r) + -(gamNum * v2)),
    Int.add_left_comm (gamNum * v1) (-(gamDen * r)) (-(gamNum * v2)),
    ← Int.add_assoc (gamDen * r) (-(gamDen * r)) (gamNum * v1 + -(gamNum * v2)),
    Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg, ← Int.mul_sub]

theorem bellman_contraction_nonneg (gamNum gamDen diff : Int)
    (hg0 : 0 <= gamNum) (hgd : gamNum <= gamDen) (hd : 0 <= diff) :
    0 <= gamNum * diff ∧ gamNum * diff <= gamDen * diff :=
  ⟨Int.mul_nonneg hg0 hd, Int.mul_le_mul_of_nonneg_right hgd hd⟩

theorem bellman_monotone_in_value (r gamNum gamDen v1 v2 : Int)
    (hg : 0 <= gamNum) (hv : v1 <= v2) :
    bellmanBackup r gamNum gamDen v1 <= bellmanBackup r gamNum gamDen v2 := by
  unfold bellmanBackup
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hv hg) (gamDen * r)

theorem bellman_monotone_in_reward (r1 r2 gamNum gamDen v : Int)
    (hd : 0 <= gamDen) (hr : r1 <= r2) :
    bellmanBackup r1 gamNum gamDen v <= bellmanBackup r2 gamNum gamDen v := by
  unfold bellmanBackup
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hr hd) (gamNum * v)

theorem fixed_point_zero_gap (r gamNum gamDen v : Int) :
    bellmanBackup r gamNum gamDen v - bellmanBackup r gamNum gamDen v = 0 :=
  Int.sub_self (bellmanBackup r gamNum gamDen v)

def max2 (a b : Int) : Int := if a < b then b else a

theorem max2_ge_left (a b : Int) : a <= max2 a b := by
  unfold max2
  split
  case isTrue h => exact Int.le_of_lt h
  case isFalse _ => exact Int.le_refl a

theorem max2_ge_right (a b : Int) : b <= max2 a b := by
  unfold max2
  split
  case isTrue _ => exact Int.le_refl b
  case isFalse h => exact Int.not_lt.mp h

theorem max2_symm (a b : Int) : max2 a b = max2 b a := by
  unfold max2
  cases Int.lt_trichotomy a b with
  | inl hab =>
      have hn : ¬(b < a) := Int.not_lt.mpr (Int.le_of_lt hab)
      split
      case isTrue _ => rfl
      case isFalse hna => exact False.elim (hna hab)
  | inr hge =>
      cases hge with
      | inl heq => rw [heq]
      | inr hba =>
        have hna : ¬(a < b) := Int.not_lt.mpr (Int.le_of_lt hba)
        split
        case isTrue hab => exact False.elim (hna hab)
        case isFalse _ => rfl

theorem max2_lip (a1 a2 b1 b2 e : Int)
    (ha1 : a1 <= a2 + e) (hb1 : b1 <= b2 + e) :
    max2 a1 b1 <= max2 a2 b2 + e := by
  unfold max2
  split
  case isTrue _ => exact Int.le_trans hb1 (Int.add_le_add_right (max2_ge_right a2 b2) e)
  case isFalse _ => exact Int.le_trans ha1 (Int.add_le_add_right (max2_ge_left a2 b2) e)

def softBoundGap (vMax eps : Int) : Int := (vMax + eps) - vMax

theorem gumbel_calibration_margin (vMax eps : Int) (he : 0 <= eps) :
    0 <= softBoundGap vMax eps := by
  unfold softBoundGap
  rw [Int.add_comm vMax eps, Int.add_sub_cancel]
  exact he

def ensembleMax2 (q1 q2 : Int) : Int := max2 q1 q2

theorem ensemble_dominates_member1 (q1 q2 : Int) :
    q1 <= ensembleMax2 q1 q2 := max2_ge_left q1 q2

theorem ensemble_dominates_member2 (q1 q2 : Int) :
    q2 <= ensembleMax2 q1 q2 := max2_ge_right q1 q2

def diffusionNoiseBudget (a2 s2 : Int) : Int := a2 + s2

theorem vp_schedule_variance_conservation (a2 total : Int) (h1 : a2 <= total) :
    diffusionNoiseBudget a2 (total - a2) = total ∧ 0 <= total - a2 := by
  unfold diffusionNoiseBudget
  constructor
  · rw [Int.add_comm a2 (total - a2), Int.sub_add_cancel]
  · exact Int.sub_nonneg.mpr h1

theorem discount_contraction_margin (gamDen gamNum : Int) (h : gamNum < gamDen) :
    0 < gamDen - gamNum := Int.sub_pos.mpr h

theorem prior_policy_weight_pos (m qShift : Int) (hm : 0 < m) (hq : 0 < qShift) :
    0 < m * qShift := Int.mul_pos hm hq

theorem q_target_linear_scaling (r1 r2 g d v1 v2 : Int) :
    bellmanBackup (r1 + r2) g d (v1 + v2) =
      bellmanBackup r1 g d v1 + bellmanBackup r2 g d v2 := by
  unfold bellmanBackup
  rw [Int.mul_add, Int.mul_add]
  simp only [Int.add_assoc, Int.add_left_comm]

theorem temperature_beta_pos_inv (beta : Int) (hb : 0 < beta) :
    0 < beta + 1 := Int.add_pos hb (by decide : (0 : Int) < 1)

theorem max2_idempotent (a : Int) : max2 a a = a := by
  unfold max2
  split
  case isTrue _ => rfl
  case isFalse _ => rfl

theorem advantage_baseline_shift (q v : Int) :
    (q - v) + v = q := Int.sub_add_cancel q v

theorem concrete_bellman_step_check :
    bellmanBackup 2 3 4 5 = 23 ∧ max2 7 3 = 7 := by
  decide

end SoftBellmanEvQLearning
