/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11341
  Wang & Xi — Self-Sizing Pilot Inclusion Probability & Pooled Weights
  (20 theorems, Init-only).
-/

namespace SelfSizingPilotCalibrationWeights

def pooledQ (u secondStage : Int) : Int := u + secondStage

def weightExp (w one : Int) : Int := w + (one - w)

def ruleClip (lam b : Int) : Int := if lam * b <= 1 then lam * b else 1

theorem weightExp_unbiased (w one : Int) : weightExp w one = one := by
  unfold weightExp
  rw [@Int.sub_eq_add_neg one w, Int.add_comm one (-w), <- Int.add_assoc w (-w) one, Int.add_right_neg, Int.zero_add]

theorem weightExp_zero_w (one : Int) : weightExp 0 one = one := weightExp_unbiased 0 one

theorem weightExp_full_w (one : Int) : weightExp one one = one := weightExp_unbiased one one

theorem pooledQ_ge_pilot {u secondStage : Int} (hs : 0 <= secondStage) :
    u <= pooledQ u secondStage := by
  unfold pooledQ
  have h := Int.add_le_add_left hs u
  rw [Int.add_zero] at h
  exact h

theorem pooledQ_no_stage2 (u : Int) : pooledQ u 0 = u := Int.add_zero u

theorem pooledQ_mono_stage2 {u s1 s2 : Int} (h : s1 <= s2) :
    pooledQ u s1 <= pooledQ u s2 := Int.add_le_add_left h u

theorem pooledQ_mono_u {u1 u2 s : Int} (h : u1 <= u2) :
    pooledQ u1 s <= pooledQ u2 s := Int.add_le_add_right h s

theorem pooledQ_nonneg {u s : Int} (hu : 0 <= u) (hs : 0 <= s) : 0 <= pooledQ u s :=
  Int.add_nonneg hu hs

theorem ruleClip_le_one (lam b : Int) : ruleClip lam b <= 1 := by
  unfold ruleClip
  split
  · next h => exact h
  · exact Int.le_refl 1

theorem ruleClip_le_prod (lam b : Int) : ruleClip lam b <= lam * b := by
  unfold ruleClip
  split
  · exact Int.le_refl _
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem ruleClip_nonneg {lam b : Int} (hl : 0 <= lam) (hb : 0 <= b) :
    0 <= ruleClip lam b := by
  unfold ruleClip
  split
  · exact Int.mul_nonneg hl hb
  · exact Int.le_of_lt (by decide : (0 : Int) < 1)

theorem ruleClip_zero_b (lam : Int) : ruleClip lam 0 = 0 := by
  unfold ruleClip
  rw [Int.mul_zero]
  split
  · rfl
  · next hn => exact absurd (Int.le_of_lt (by decide : (0 : Int) < 1)) hn

theorem ruleClip_zero_lam (b : Int) : ruleClip 0 b = 0 := by
  unfold ruleClip
  rw [Int.zero_mul]
  split
  · rfl
  · next hn => exact absurd (Int.le_of_lt (by decide : (0 : Int) < 1)) hn

theorem ruleClip_mono_b {lam b1 b2 : Int} (hl : 0 <= lam) (hb : b1 <= b2) :
    ruleClip lam b1 <= ruleClip lam b2 := by
  unfold ruleClip
  have hm := Int.mul_le_mul_of_nonneg_left hb hl
  split
  · next h1 =>
    split
    · exact hm
    · exact h1
  · next hn1 =>
    split
    · next h2 => exact absurd (Int.le_trans hm h2) hn1
    · exact Int.le_refl 1

theorem ruleClip_mono_lam {l1 l2 b : Int} (hl : l1 <= l2) (hb : 0 <= b) :
    ruleClip l1 b <= ruleClip l2 b := by
  unfold ruleClip
  have hm := Int.mul_le_mul_of_nonneg_right hl hb
  split
  · next h1 =>
    split
    · exact hm
    · exact h1
  · next hn1 =>
    split
    · next h2 => exact absurd (Int.le_trans hm h2) hn1
    · exact Int.le_refl 1

theorem ruleClip_idem (lam b : Int) : ruleClip 1 (ruleClip lam b) = ruleClip lam b := by
  unfold ruleClip
  split
  · next h =>
    rw [Int.one_mul]
    split
    · rfl
    · next hn => exact absurd h hn
  · rw [Int.one_mul]
    split
    · rfl
    · next hn => exact absurd (Int.le_refl 1) hn

theorem weightExp_sample : weightExp 3 10 = 10 := rfl

theorem pooledQ_sample : pooledQ 4 5 = 9 := rfl

theorem ruleClip_sample_below : ruleClip 1 0 = 0 := rfl

theorem ruleClip_sample_cap : ruleClip 2 3 = 1 := rfl

end SelfSizingPilotCalibrationWeights
