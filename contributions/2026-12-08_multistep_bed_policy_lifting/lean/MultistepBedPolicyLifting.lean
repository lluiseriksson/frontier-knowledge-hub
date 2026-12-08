/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11654
  Rossa, Iqbal & Rainforth — Multistep Bayesian Experimental Design
  (20 theorems, Init-only).
-/

namespace MultistepBedPolicyLifting

def trajLoss2 (l1 l2 r1 r2 : Int) : Int := l1 * r1 + l2 * r2

def minRisk2 (a b : Int) : Int := if a <= b then a else b

theorem trajLoss2_terminal_only (l2 r1 r2 : Int) :
    trajLoss2 0 l2 r1 r2 = l2 * r2 := by
  unfold trajLoss2
  rw [Int.zero_mul, Int.zero_add]

theorem trajLoss2_step1_only (l1 r1 r2 : Int) :
    trajLoss2 l1 0 r1 r2 = l1 * r1 := by
  unfold trajLoss2
  rw [Int.zero_mul, Int.add_zero]

theorem trajLoss2_nonneg {l1 l2 r1 r2 : Int}
    (hl1 : 0 <= l1) (hl2 : 0 <= l2) (hr1 : 0 <= r1) (hr2 : 0 <= r2) :
    0 <= trajLoss2 l1 l2 r1 r2 :=
  Int.add_nonneg (Int.mul_nonneg hl1 hr1) (Int.mul_nonneg hl2 hr2)

theorem trajLoss2_mono_risk {l1 l2 r1a r1b r2a r2b : Int}
    (hl1 : 0 <= l1) (hl2 : 0 <= l2) (h1 : r1a <= r1b) (h2 : r2a <= r2b) :
    trajLoss2 l1 l2 r1a r2a <= trajLoss2 l1 l2 r1b r2b :=
  Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hl1) (Int.mul_le_mul_of_nonneg_left h2 hl2)

theorem trajLoss2_mono_weights {l1a l1b l2a l2b r1 r2 : Int}
    (hr1 : 0 <= r1) (hr2 : 0 <= r2) (h1 : l1a <= l1b) (h2 : l2a <= l2b) :
    trajLoss2 l1a l2a r1 r2 <= trajLoss2 l1b l2b r1 r2 :=
  Int.add_le_add (Int.mul_le_mul_of_nonneg_right h1 hr1) (Int.mul_le_mul_of_nonneg_right h2 hr2)

theorem trajLoss2_uniform_diag (l1 l2 r : Int) :
    trajLoss2 l1 l2 r r = (l1 + l2) * r := by
  unfold trajLoss2
  exact (Int.add_mul l1 l2 r).symm

theorem trajLoss2_swap (l1 l2 r1 r2 : Int) :
    trajLoss2 l1 l2 r1 r2 = trajLoss2 l2 l1 r2 r1 :=
  Int.add_comm (l1 * r1) (l2 * r2)

theorem trajLoss2_scale (c l1 l2 r1 r2 : Int) :
    c * trajLoss2 l1 l2 r1 r2 = trajLoss2 (c * l1) (c * l2) r1 r2 := by
  unfold trajLoss2
  rw [Int.mul_add c (l1 * r1) (l2 * r2), <- Int.mul_assoc c l1 r1, <- Int.mul_assoc c l2 r2]

theorem minRisk2_le_left (a b : Int) : minRisk2 a b <= a := by
  unfold minRisk2
  split
  · exact Int.le_refl a
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem minRisk2_le_right (a b : Int) : minRisk2 a b <= b := by
  unfold minRisk2
  split
  · next h => exact h
  · exact Int.le_refl b

theorem minRisk2_comm (a b : Int) : minRisk2 a b = minRisk2 b a := by
  unfold minRisk2
  split
  · next hab =>
    split
    · next hba => exact Int.le_antisymm hab hba
    · rfl
  · next hnab =>
    split
    · rfl
    · next hnba => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hnab)) hnba

theorem minRisk2_idem (a : Int) : minRisk2 a a = a := by
  unfold minRisk2
  split <;> rfl

theorem minRisk2_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    0 <= minRisk2 a b := by
  unfold minRisk2
  split
  · exact ha
  · exact hb

theorem minRisk2_split_subadd (a1 a2 b1 b2 : Int) :
    minRisk2 a1 b1 + minRisk2 a2 b2 <= minRisk2 (a1 + a2) (b1 + b2) := by
  have le_mr : ∀ x a b : Int, x <= a -> x <= b -> x <= minRisk2 a b := fun x a b ha hb => by
    unfold minRisk2
    split
    · exact ha
    · exact hb
  exact le_mr _ (a1 + a2) (b1 + b2)
    (Int.add_le_add (minRisk2_le_left a1 b1) (minRisk2_le_left a2 b2))
    (Int.add_le_add (minRisk2_le_right a1 b1) (minRisk2_le_right a2 b2))

theorem minRisk2_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    minRisk2 a1 b1 <= minRisk2 a2 b2 := by
  have le_mr : ∀ x a b : Int, x <= a -> x <= b -> x <= minRisk2 a b := fun x a b h1 h2 => by
    unfold minRisk2
    split
    · exact h1
    · exact h2
  exact le_mr _ a2 b2
    (Int.le_trans (minRisk2_le_left a1 b1) ha)
    (Int.le_trans (minRisk2_le_right a1 b1) hb)

theorem minRisk2_zero_left {b : Int} (hb : 0 <= b) : minRisk2 0 b = 0 := by
  unfold minRisk2
  split
  · rfl
  · next hn => exact absurd hb hn

theorem trajLoss2_ge_term2 {l1 l2 r1 r2 : Int} (hl1 : 0 <= l1) (hr1 : 0 <= r1) :
    l2 * r2 <= trajLoss2 l1 l2 r1 r2 := by
  unfold trajLoss2
  have h := Int.add_le_add_right (Int.mul_nonneg hl1 hr1) (l2 * r2)
  rw [Int.zero_add] at h
  exact h

theorem trajLoss2_sample : trajLoss2 1 2 3 1 = 5 := rfl

theorem minRisk2_sample : minRisk2 4 7 = 4 := rfl

theorem blackwell_sample_gap : minRisk2 3 5 + minRisk2 2 1 <= minRisk2 (3 + 2) (5 + 1) := by
  decide

end MultistepBedPolicyLifting
