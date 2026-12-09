-- AdaptiveRefreshableMemory.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10052

namespace AdaptiveRefreshableMemory

def min2 (a b : Int) : Int := if a <= b then a else b

def memStepUpper (mPrev drop : Int) : Int := mPrev - drop + 1

def logRetAccum (rPrev stepLog : Int) : Int := rPrev + stepLog

def keepGate (r logThresh : Int) : Int := if logThresh <= r then 1 else 0

def windowSize (w q : Int) : Int := min2 w q

theorem min2_le_left (a b : Int) : min2 a b <= a := by
  dsimp [min2]
  split
  · exact Int.le_refl a
  · rename_i h; exact Int.le_of_lt (Int.lt_of_not_ge h)

theorem min2_le_right (a b : Int) : min2 a b <= b := by
  dsimp [min2]
  split
  · assumption
  · exact Int.le_refl b

theorem min2_pos (a b : Int) (ha : 0 < a) (hb : 0 < b) : 0 < min2 a b := by
  dsimp [min2]
  split
  · exact ha
  · exact hb

theorem min2_step_increase (w q : Int) :
    min2 w q <= min2 w (q + 1) := by
  dsimp [min2]
  split
  · rename_i h1
    split
    · exact Int.le_refl w
    · have ha := Int.add_le_add_left (by decide : (0 : Int) <= 1) q
      rw [Int.add_zero] at ha
      exact Int.le_trans h1 ha
  · rename_i hn1
    have hlt : q < w := Int.lt_of_not_ge hn1
    split
    · exact Int.le_of_lt hlt
    · have ha := Int.add_le_add_left (by decide : (0 : Int) <= 1) q
      rwa [Int.add_zero] at ha

theorem memStepUpper_bound (mPrev q drop : Int) (hm : mPrev <= q) (hd : 0 <= drop) :
    memStepUpper mPrev drop <= q + 1 := by
  dsimp [memStepUpper]
  have h1 : mPrev - drop <= mPrev := by
    have hdiff : mPrev - (mPrev - drop) = drop := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      have ha : mPrev + (-mPrev + drop) = (mPrev + -mPrev) + drop := by ac_rfl
      rw [ha, Int.add_right_neg, Int.zero_add]
    have hnn : 0 <= mPrev - (mPrev - drop) := by rwa [hdiff]
    exact Int.sub_nonneg.mp hnn
  exact Int.add_le_add_right (Int.le_trans h1 hm) 1

theorem memStepUpper_zero_drop (mPrev : Int) :
    memStepUpper mPrev 0 = mPrev + 1 := by
  dsimp [memStepUpper]
  rw [Int.sub_zero]

theorem memStepUpper_full_drop (mPrev : Int) :
    memStepUpper mPrev mPrev = 1 := by
  dsimp [memStepUpper]
  rw [Int.sub_self, Int.zero_add]

theorem memStepUpper_monotone (m1 m2 d : Int) (hm : m1 <= m2) :
    memStepUpper m1 d <= memStepUpper m2 d := by
  dsimp [memStepUpper]
  exact Int.add_le_add_right (Int.add_le_add_right hm (-d)) 1

theorem memStepUpper_antitone_drop (m d1 d2 : Int) (hd : d1 <= d2) :
    memStepUpper m d2 <= memStepUpper m d1 := by
  dsimp [memStepUpper]
  exact Int.add_le_add_right (Int.add_le_add_left (Int.neg_le_neg hd) m) 1

theorem logRetAccum_nonincreasing (rPrev stepLog : Int) (hs : stepLog <= 0) :
    logRetAccum rPrev stepLog <= rPrev := by
  dsimp [logRetAccum]
  have ha := Int.add_le_add_left hs rPrev
  rwa [Int.add_zero] at ha

theorem logRetAccum_assoc (r s1 s2 : Int) :
    logRetAccum (logRetAccum r s1) s2 = logRetAccum r (s1 + s2) := by
  dsimp [logRetAccum]
  exact Int.add_assoc r s1 s2

theorem keepGate_binary (r th : Int) :
    keepGate r th = 0 ∨ keepGate r th = 1 := by
  dsimp [keepGate]
  split
  · exact Or.inr rfl
  · exact Or.inl rfl

theorem keepGate_bounds (r th : Int) :
    0 <= keepGate r th ∧ keepGate r th <= 1 := by
  dsimp [keepGate]
  split
  · exact ⟨by decide, Int.le_refl 1⟩
  · exact ⟨Int.le_refl 0, by decide⟩

theorem keepGate_monotone (r1 r2 th : Int) (hr : r1 <= r2) :
    keepGate r1 th <= keepGate r2 th := by
  dsimp [keepGate]
  split
  · rename_i h1
    split
    · exact Int.le_refl 1
    · rename_i hn2; exact absurd (Int.le_trans h1 hr) hn2
  · split
    · decide
    · exact Int.le_refl 0

theorem retention_eviction_irreversible (rPrev stepLog th : Int)
    (hs : stepLog <= 0) (hevict : keepGate rPrev th = 0) :
    keepGate (logRetAccum rPrev stepLog) th = 0 := by
  have hle := logRetAccum_nonincreasing rPrev stepLog hs
  have hgm := keepGate_monotone (logRetAccum rPrev stepLog) rPrev th hle
  rw [hevict] at hgm
  have h0 := (keepGate_bounds (logRetAccum rPrev stepLog) th).1
  exact Int.le_antisymm hgm h0

theorem windowSize_comm (a b : Int) :
    windowSize a b = windowSize b a := by
  dsimp [windowSize, min2]
  split
  · rename_i hab
    split
    · rename_i hba; exact Int.le_antisymm hab hba
    · rfl
  · rename_i hnab
    split
    · rfl
    · rename_i hnba
      exact absurd (Int.lt_trans (Int.lt_of_not_ge hnab) (Int.lt_of_not_ge hnba)) (Int.lt_irrefl b)

theorem windowSize_recent_bounded (w q : Int) (hw : 1 <= w) (hq : 1 <= q) :
    1 <= windowSize w q :=
  min2_pos w q hw hq

theorem survival_ratio_monotone_mul (s p : Int) (hs : 0 <= s) (hp : 0 <= p) (hle : p <= 1) :
    s * p <= s := by
  have _ : 0 <= p := hp
  have hm := Int.mul_le_mul_of_nonneg_left hle hs
  rwa [Int.mul_one] at hm

theorem survival_product_nonneg (s1 s2 : Int) (h1 : 0 <= s1) (h2 : 0 <= s2) :
    0 <= s1 * s2 :=
  Int.mul_nonneg h1 h2

theorem keepGate_at_threshold (th : Int) :
    keepGate th th = 1 := by
  dsimp [keepGate]
  split
  · rfl
  · rename_i h; exact absurd (Int.le_refl th) h

end AdaptiveRefreshableMemory
