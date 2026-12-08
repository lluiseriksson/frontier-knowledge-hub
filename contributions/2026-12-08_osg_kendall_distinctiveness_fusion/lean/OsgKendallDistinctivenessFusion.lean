/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11259
  Zhu, Wang, Li, Zhu, Bai & Wang — OSG Distinctiveness & Kendall Independence
  (20 theorems, Init-only).
-/

namespace OsgKendallDistinctivenessFusion

def distinct3 (s1 s2 s3 m : Int) : Int := 3 * m - (s1 + s2 + s3)

def pairCount (b : Int) : Int := b * (b - 1)

def indepMargin (totPairs absSum : Int) : Int := totPairs - absSum

theorem distinct3_nonneg {s1 s2 s3 m : Int} (h1 : s1 <= m) (h2 : s2 <= m) (h3 : s3 <= m) :
    0 <= distinct3 s1 s2 s3 m := by
  unfold distinct3
  have hs : s1 + s2 + s3 <= m + m + m := Int.add_le_add (Int.add_le_add h1 h2) h3
  have hm : m + m + m = 3 * m := by
    rw [show (3 : Int) = 2 + 1 from rfl, Int.add_mul 2 1 m, Int.two_mul m, Int.one_mul m]
  rw [hm] at hs
  exact Int.sub_nonneg_of_le hs

theorem distinct3_flat (v : Int) : distinct3 v v v v = 0 := by
  unfold distinct3
  have hm : v + v + v = 3 * v := by
    rw [show (3 : Int) = 2 + 1 from rfl, Int.add_mul 2 1 v, Int.two_mul v, Int.one_mul v]
  rw [hm, Int.sub_self]

theorem distinct3_mono_max {s1 s2 s3 m1 m2 : Int} (hm : m1 <= m2) :
    distinct3 s1 s2 s3 m1 <= distinct3 s1 s2 s3 m2 :=
  Int.sub_le_sub_right
    (Int.mul_le_mul_of_nonneg_left hm (Int.le_of_lt (by decide : (0 : Int) < 3)))
    (s1 + s2 + s3)

theorem distinct3_shift (s1 s2 s3 m c : Int) :
    distinct3 (s1 + c) (s2 + c) (s3 + c) (m + c) = distinct3 s1 s2 s3 m := by
  unfold distinct3
  have hsum : (s1 + c) + (s2 + c) + (s3 + c) = (s1 + s2 + s3) + 3 * c := by
    rw [Int.add_assoc s1 c (s2 + c), Int.add_comm c (s2 + c), Int.add_assoc s2 c c]
    rw [<- Int.add_assoc s1 s2 (c + c), Int.add_assoc (s1 + s2) (c + c) (s3 + c)]
    rw [Int.add_comm (c + c) (s3 + c), Int.add_assoc s3 c (c + c)]
    rw [<- Int.add_assoc (s1 + s2) s3 (c + (c + c))]
    have hc : c + (c + c) = 3 * c := by
      rw [show (3 : Int) = 1 + 2 from rfl, Int.add_mul 1 2 c, Int.one_mul, Int.two_mul]
    rw [hc]
  rw [hsum, Int.mul_add 3 m c, Int.add_sub_add_right]

theorem distinct3_perm12 (s1 s2 s3 m : Int) :
    distinct3 s1 s2 s3 m = distinct3 s2 s1 s3 m := by
  unfold distinct3
  rw [Int.add_comm s1 s2]

theorem distinct3_mono_s3 {s1 s2 s3a s3b m : Int} (h : s3a <= s3b) :
    distinct3 s1 s2 s3b m <= distinct3 s1 s2 s3a m :=
  Int.sub_le_sub_left (Int.add_le_add_left h (s1 + s2)) (3 * m)

theorem distinct3_zero_scores (m : Int) : distinct3 0 0 0 m = 3 * m := by
  unfold distinct3
  rw [Int.add_zero, Int.add_zero, Int.sub_zero]

theorem pairCount_two : pairCount 2 = 2 := rfl

theorem pairCount_nonneg {b : Int} (hb : 1 <= b) : 0 <= pairCount b :=
  Int.mul_nonneg (Int.le_trans (by decide : (0 : Int) <= 1) hb) (Int.sub_nonneg_of_le hb)

theorem pairCount_pos {b : Int} (hb : 2 <= b) : 0 < pairCount b :=
  Int.mul_pos (Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hb)
    (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.sub_le_sub_right hb 1))

theorem pairCount_mono {b1 b2 : Int} (hb0 : 1 <= b1) (hb : b1 <= b2) :
    pairCount b1 <= pairCount b2 :=
  Int.mul_le_mul hb (Int.sub_le_sub_right hb 1)
    (Int.sub_nonneg_of_le hb0)
    (Int.le_trans (by decide : (0 : Int) <= 1) (Int.le_trans hb0 hb))

theorem indepMargin_nonneg {totPairs absSum : Int} (h : absSum <= totPairs) :
    0 <= indepMargin totPairs absSum :=
  Int.sub_nonneg_of_le h

theorem indepMargin_zero_corr (totPairs : Int) : indepMargin totPairs 0 = totPairs :=
  Int.sub_zero totPairs

theorem indepMargin_full_corr (totPairs : Int) : indepMargin totPairs totPairs = 0 :=
  Int.sub_self totPairs

theorem indepMargin_le_tot {totPairs absSum : Int} (h : 0 <= absSum) :
    indepMargin totPairs absSum <= totPairs :=
  Int.sub_le_self totPairs h

theorem indepMargin_anti {tot a1 a2 : Int} (h : a1 <= a2) :
    indepMargin tot a2 <= indepMargin tot a1 :=
  Int.sub_le_sub_left h tot

theorem indepMargin_mono_tot {t1 t2 absSum : Int} (h : t1 <= t2) :
    indepMargin t1 absSum <= indepMargin t2 absSum :=
  Int.sub_le_sub_right h absSum

theorem distinct3_sample : distinct3 4 1 1 4 = 6 := rfl

theorem pairCount_sample : pairCount 4 = 12 := rfl

theorem indepMargin_sample : indepMargin 10 3 = 7 := rfl

end OsgKendallDistinctivenessFusion
