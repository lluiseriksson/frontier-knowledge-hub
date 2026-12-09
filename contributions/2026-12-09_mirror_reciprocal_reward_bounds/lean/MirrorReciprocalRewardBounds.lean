/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11000
  Shen et al. — MIRROR Reciprocal Reward Decomposition & GRPO Surrogate Envelope
  (20 theorems, Init-only).
-/

namespace MirrorReciprocalRewardBounds

def min2 (a b : Int) : Int := if _h : a <= b then a else b

def clampI (lo hi x : Int) : Int := if _h : x <= lo then lo else if _h2 : hi <= x then hi else x

def taskReward (fmt align sim rec : Int) : Int := fmt + align + sim + rec

def fullReward (fmt align sim rec wPhy rPhy : Int) : Int :=
  taskReward fmt align sim rec + wPhy * rPhy

def grpoSurr (r adv c : Int) : Int := min2 (r * adv) (c * adv)

theorem min2_le_left (a b : Int) : min2 a b <= a := by
  unfold min2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_refl a
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total a b with
    | Or.inl hab => exact False.elim (h hab)
    | Or.inr hba => exact hba

theorem min2_le_right (a b : Int) : min2 a b <= b := by
  unfold min2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl b

theorem min2_idem (a : Int) : min2 a a = a := by
  unfold min2
  rw [dite_eq_left (Int.le_refl a)]

theorem min2_comm (a b : Int) : min2 a b = min2 b a := by
  unfold min2
  match (inferInstance : Decidable (a <= b)), (inferInstance : Decidable (b <= a)) with
  | isTrue hab, isTrue hba =>
    rw [dite_eq_left hab, dite_eq_left hba]
    exact Int.le_antisymm hab hba
  | isTrue hab, isFalse hnba => rw [dite_eq_left hab, dite_eq_right hnba]
  | isFalse hnab, isTrue hba => rw [dite_eq_right hnab, dite_eq_left hba]
  | isFalse hnab, isFalse hnba =>
    exact False.elim (match Int.le_total a b with | Or.inl h => hnab h | Or.inr h => hnba h)

theorem grpoSurr_le_unclipped (r adv c : Int) : grpoSurr r adv c <= r * adv :=
  min2_le_left (r * adv) (c * adv)

theorem grpoSurr_le_clipped (r adv c : Int) : grpoSurr r adv c <= c * adv :=
  min2_le_right (r * adv) (c * adv)

theorem grpoSurr_at_eq (r adv : Int) : grpoSurr r adv r = r * adv :=
  min2_idem (r * adv)

theorem grpoSurr_zero_adv (r c : Int) : grpoSurr r 0 c = 0 := by
  unfold grpoSurr
  rw [Int.mul_zero r, Int.mul_zero c, min2_idem]

theorem clampI_eq_self {lo hi x : Int} (h1 : lo <= x) (h2 : x <= hi) : clampI lo hi x = x := by
  unfold clampI
  match (inferInstance : Decidable (x <= lo)), (inferInstance : Decidable (hi <= x)) with
  | isTrue hxlo, _ =>
    rw [dite_eq_left hxlo]
    exact Int.le_antisymm h1 hxlo
  | isFalse hxlo, isTrue hhix =>
    rw [dite_eq_right hxlo, dite_eq_left hhix]
    exact (Int.le_antisymm h2 hhix).symm
  | isFalse hxlo, isFalse hhix =>
    rw [dite_eq_right hxlo, dite_eq_right hhix]

theorem clampI_lo_le {lo hi x : Int} (h : lo <= hi) : lo <= clampI lo hi x := by
  unfold clampI
  match (inferInstance : Decidable (x <= lo)), (inferInstance : Decidable (hi <= x)) with
  | isTrue hxlo, _ => rw [dite_eq_left hxlo]; exact Int.le_refl lo
  | isFalse hxlo, isTrue hhix => rw [dite_eq_right hxlo, dite_eq_left hhix]; exact h
  | isFalse hxlo, isFalse hhix =>
    rw [dite_eq_right hxlo, dite_eq_right hhix]
    match Int.le_total x lo with
    | Or.inl h1 => exact False.elim (hxlo h1)
    | Or.inr h1 => exact h1

theorem clampI_le_hi {lo hi x : Int} (h : lo <= hi) : clampI lo hi x <= hi := by
  unfold clampI
  match (inferInstance : Decidable (x <= lo)), (inferInstance : Decidable (hi <= x)) with
  | isTrue hxlo, _ => rw [dite_eq_left hxlo]; exact h
  | isFalse hxlo, isTrue hhix => rw [dite_eq_right hxlo, dite_eq_left hhix]; exact Int.le_refl hi
  | isFalse hxlo, isFalse hhix =>
    rw [dite_eq_right hxlo, dite_eq_right hhix]
    match Int.le_total hi x with
    | Or.inl h1 => exact False.elim (hhix h1)
    | Or.inr h1 => exact h1

theorem fullReward_le_task {fmt align sim rec wPhy rPhy : Int}
    (hw : 0 <= wPhy) (hp : rPhy <= 0) :
    fullReward fmt align sim rec wPhy rPhy <= taskReward fmt align sim rec := by
  unfold fullReward
  have hm : wPhy * rPhy <= 0 := by
    have h := Int.mul_le_mul_of_nonneg_left hp hw
    rw [Int.mul_zero] at h
    exact h
  have ha := Int.add_le_add_left hm (taskReward fmt align sim rec)
  rw [Int.add_zero] at ha
  exact ha

theorem fullReward_zero_phy (fmt align sim rec wPhy : Int) :
    fullReward fmt align sim rec wPhy 0 = taskReward fmt align sim rec := by
  unfold fullReward
  rw [Int.mul_zero, Int.add_zero]

theorem fullReward_nonneg {fmt align sim rec wPhy rPhy : Int}
    (hf : 0 <= fmt) (ha : 0 <= align) (hs : 0 <= sim) (hr : 0 <= rec)
    (hw : 0 <= wPhy) (hp : 0 <= rPhy) :
    0 <= fullReward fmt align sim rec wPhy rPhy := by
  unfold fullReward taskReward
  exact Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg hf ha) hs) hr) (Int.mul_nonneg hw hp)

theorem taskReward_nonneg {fmt align sim rec : Int}
    (hf : 0 <= fmt) (ha : 0 <= align) (hs : 0 <= sim) (hr : 0 <= rec) :
    0 <= taskReward fmt align sim rec := by
  unfold taskReward
  exact Int.add_nonneg (Int.add_nonneg (Int.add_nonneg hf ha) hs) hr

theorem taskReward_mono {f1 f2 a1 a2 s1 s2 r1 r2 : Int}
    (hf : f1 <= f2) (ha : a1 <= a2) (hs : s1 <= s2) (hr : r1 <= r2) :
    taskReward f1 a1 s1 r1 <= taskReward f2 a2 s2 r2 := by
  unfold taskReward
  exact Int.add_le_add (Int.add_le_add (Int.add_le_add hf ha) hs) hr

theorem taskReward_scale (k fmt align sim rec : Int) :
    taskReward (k * fmt) (k * align) (k * sim) (k * rec) = k * taskReward fmt align sim rec := by
  unfold taskReward
  rw [<- Int.mul_add k fmt align, <- Int.mul_add k (fmt + align) sim, <- Int.mul_add k (fmt + align + sim) rec]

theorem fullReward_mono_phy {fmt align sim rec wPhy p1 p2 : Int}
    (hw : 0 <= wPhy) (hp : p1 <= p2) :
    fullReward fmt align sim rec wPhy p1 <= fullReward fmt align sim rec wPhy p2 := by
  unfold fullReward
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hp hw) (taskReward fmt align sim rec)

theorem fullReward_anti_wPhy {fmt align sim rec w1 w2 rPhy : Int}
    (hw : w1 <= w2) (hp : rPhy <= 0) :
    fullReward fmt align sim rec w2 rPhy <= fullReward fmt align sim rec w1 rPhy := by
  unfold fullReward
  have hm : w2 * rPhy <= w1 * rPhy := by
    have hnn : 0 <= -rPhy := Int.neg_nonneg_of_nonpos hp
    have hl := Int.mul_le_mul_of_nonneg_right hw hnn
    have hn := Int.neg_le_neg hl
    rw [Int.mul_neg w1 rPhy, Int.neg_neg, Int.mul_neg w2 rPhy, Int.neg_neg] at hn
    exact hn
  exact Int.add_le_add_left hm (taskReward fmt align sim rec)

theorem grpoSurr_nonneg {r adv c : Int} (hr : 0 <= r) (hc : 0 <= c) (ha : 0 <= adv) :
    0 <= grpoSurr r adv c := by
  unfold grpoSurr min2
  match (inferInstance : Decidable (r * adv <= c * adv)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.mul_nonneg hr ha
  | isFalse h => rw [dite_eq_right h]; exact Int.mul_nonneg hc ha

end MirrorReciprocalRewardBounds
