/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11310
  Zhou et al. — Skill Distillation Optimal Selection Dominance & Horizon Compression
  (20 theorems, Init-only).
-/

namespace SkillDistillationSelectionGap

def selMax (a b : Int) : Int := if a <= b then b else a

def meanRegretScaled (u1 u2 u3 m : Int) : Int := 3 * m - (u1 + u2 + u3)

def horizonSaved (rawSteps kSkills skillLen : Int) : Int :=
  rawSteps - kSkills * skillLen

theorem selMax_ge_left (a b : Int) : a <= selMax a b := by
  unfold selMax
  split
  · next h => exact h
  · exact Int.le_refl a

theorem selMax_ge_right (a b : Int) : b <= selMax a b := by
  unfold selMax
  split
  · exact Int.le_refl b
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem selMax_comm (a b : Int) : selMax a b = selMax b a := by
  unfold selMax
  split
  · next h1 =>
    split
    · next h2 => exact Int.le_antisymm h2 h1
    · rfl
  · next hn1 =>
    split
    · rfl
    · next hn2 => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hn1)) hn2

theorem selMax_idem (a : Int) : selMax a a = a := by
  unfold selMax
  split
  · rfl
  · next hn => exact absurd (Int.le_refl a) hn

theorem selMax_avg_le_max (a b : Int) : a + b <= selMax a b + selMax a b :=
  Int.add_le_add (selMax_ge_left a b) (selMax_ge_right a b)

theorem selMax_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    selMax a1 b1 <= selMax a2 b2 := by
  unfold selMax
  split
  · split
    · exact hb
    · next hn2 => exact Int.le_trans hb (Int.le_of_lt (Int.lt_of_not_ge hn2))
  · split
    · next h => exact Int.le_trans ha h
    · exact ha

theorem meanRegretScaled_nonneg {u1 u2 u3 m : Int} (h1 : u1 <= m) (h2 : u2 <= m) (h3 : u3 <= m) :
    0 <= meanRegretScaled u1 u2 u3 m := by
  unfold meanRegretScaled
  have hs := Int.add_le_add (Int.add_le_add h1 h2) h3
  have hm : m + m + m = 3 * m := by
    rw [show (3 : Int) = 2 + 1 from rfl, Int.add_mul 2 1 m, Int.two_mul m, Int.one_mul m]
  rw [hm] at hs
  exact Int.sub_nonneg_of_le hs

theorem meanRegretScaled_uniform (u : Int) : meanRegretScaled u u u u = 0 := by
  unfold meanRegretScaled
  have hm : u + u + u = 3 * u := by
    rw [show (3 : Int) = 2 + 1 from rfl, Int.add_mul 2 1 u, Int.two_mul u, Int.one_mul u]
  rw [hm, Int.sub_self]

theorem meanRegretScaled_shift (u1 u2 u3 m c : Int) :
    meanRegretScaled (u1 + c) (u2 + c) (u3 + c) (m + c) = meanRegretScaled u1 u2 u3 m := by
  unfold meanRegretScaled
  have hs : (u1 + c) + (u2 + c) + (u3 + c) = (u1 + u2 + u3) + 3 * c := by
    rw [Int.add_assoc u1 c (u2 + c), Int.add_comm c (u2 + c), Int.add_assoc u2 c c]
    rw [<- Int.add_assoc u1 u2 (c + c), Int.add_assoc (u1 + u2) (c + c) (u3 + c)]
    rw [Int.add_comm (c + c) (u3 + c), Int.add_assoc u3 c (c + c)]
    rw [<- Int.add_assoc (u1 + u2) u3 (c + (c + c))]
    have hc : c + (c + c) = 3 * c := by
      rw [show (3 : Int) = 1 + 2 from rfl, Int.add_mul 1 2 c, Int.one_mul, Int.two_mul]
    rw [hc]
  rw [hs, Int.mul_add 3 m c, Int.add_sub_add_right]

theorem horizonSaved_nonneg {raw k len : Int} (h : k * len <= raw) :
    0 <= horizonSaved raw k len :=
  Int.sub_nonneg_of_le h

theorem horizonSaved_le_raw {raw k len : Int} (hk : 0 <= k) (hl : 0 <= len) :
    horizonSaved raw k len <= raw :=
  Int.sub_le_self raw (Int.mul_nonneg hk hl)

theorem horizonSaved_zero_skills (raw len : Int) : horizonSaved raw 0 len = raw := by
  unfold horizonSaved
  rw [Int.zero_mul, Int.sub_zero]

theorem horizonSaved_exact_match (raw : Int) : horizonSaved raw raw 1 = 0 := by
  unfold horizonSaved
  rw [Int.mul_one, Int.sub_self]

theorem horizonSaved_mono_raw {r1 r2 k len : Int} (h : r1 <= r2) :
    horizonSaved r1 k len <= horizonSaved r2 k len :=
  Int.sub_le_sub_right h (k * len)

theorem horizonSaved_anti_k {raw k1 k2 len : Int} (hk : k1 <= k2) (hl : 0 <= len) :
    horizonSaved raw k2 len <= horizonSaved raw k1 len :=
  Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_right hk hl) raw

theorem horizonSaved_anti_len {raw k l1 l2 : Int} (hk : 0 <= k) (hl : l1 <= l2) :
    horizonSaved raw k l2 <= horizonSaved raw k l1 :=
  Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hl hk) raw

theorem selMax_sample : selMax 4 9 = 9 := rfl

theorem meanRegretScaled_sample : meanRegretScaled 6 4 7 7 = 4 := rfl

theorem horizonSaved_sample : horizonSaved 120 12 4 = 72 := rfl

theorem meanRegretScaled_uniform_sample : meanRegretScaled 5 5 5 5 = 0 := rfl

end SkillDistillationSelectionGap
