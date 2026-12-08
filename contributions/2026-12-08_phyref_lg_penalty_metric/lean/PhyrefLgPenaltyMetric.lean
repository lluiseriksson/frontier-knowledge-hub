/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11192
  Li, Wu & Zhang — PhyRef False-Positive Penalized Referring Metric Bounds
  (20 theorems, Init-only).
-/

namespace PhyrefLgPenaltyMetric

def jfLgNum (sPres totT nFp : Int) : Int := sPres * (totT - nFp)

def fpPenaltyNum (sPres nFp : Int) : Int := sPres * nFp

theorem jfLgNum_zero_fp (sPres totT : Int) : jfLgNum sPres totT 0 = sPres * totT := by
  unfold jfLgNum
  rw [Int.sub_zero]

theorem jfLgNum_all_fp (sPres totT : Int) : jfLgNum sPres totT totT = 0 := by
  unfold jfLgNum
  rw [Int.sub_self, Int.mul_zero]

theorem jfLgNum_zero_score (totT nFp : Int) : jfLgNum 0 totT nFp = 0 := by
  unfold jfLgNum
  rw [Int.zero_mul]

theorem fpPenalty_conservation (sPres totT nFp : Int) :
    jfLgNum sPres totT nFp + fpPenaltyNum sPres nFp = sPres * totT := by
  unfold jfLgNum fpPenaltyNum
  rw [<- Int.mul_add sPres (totT - nFp) nFp, Int.sub_add_cancel]

theorem jfLgNum_deficit (sPres totT nFp : Int) :
    sPres * totT - jfLgNum sPres totT nFp = fpPenaltyNum sPres nFp := by
  unfold jfLgNum fpPenaltyNum
  rw [Int.mul_sub sPres totT nFp]
  rw [@Int.sub_eq_add_neg (sPres * totT) (sPres * totT - sPres * nFp), @Int.neg_sub (sPres * totT) (sPres * nFp)]
  rw [@Int.sub_eq_add_neg (sPres * nFp) (sPres * totT), Int.add_comm (sPres * nFp) (-(sPres * totT))]
  rw [<- Int.add_assoc (sPres * totT) (-(sPres * totT)) (sPres * nFp), Int.add_right_neg, Int.zero_add]

theorem jfLgNum_nonneg {sPres totT nFp : Int} (hs : 0 <= sPres) (hfp : nFp <= totT) :
    0 <= jfLgNum sPres totT nFp := by
  unfold jfLgNum
  exact Int.mul_nonneg hs (Int.sub_nonneg_of_le hfp)

theorem fpPenaltyNum_nonneg {sPres nFp : Int} (hs : 0 <= sPres) (hfp : 0 <= nFp) :
    0 <= fpPenaltyNum sPres nFp :=
  Int.mul_nonneg hs hfp

theorem jfLgNum_le_clean {sPres totT nFp : Int} (hs : 0 <= sPres) (hfp : 0 <= nFp) :
    jfLgNum sPres totT nFp <= sPres * totT := by
  rw [<- fpPenalty_conservation sPres totT nFp]
  have h1 := Int.add_le_add_left (fpPenaltyNum_nonneg hs hfp) (jfLgNum sPres totT nFp)
  rw [Int.add_zero] at h1
  exact h1

theorem jfLgNum_mono_score {s1 s2 totT nFp : Int} (hs : s1 <= s2) (hfp : nFp <= totT) :
    jfLgNum s1 totT nFp <= jfLgNum s2 totT nFp := by
  unfold jfLgNum
  exact Int.mul_le_mul_of_nonneg_right hs (Int.sub_nonneg_of_le hfp)

theorem jfLgNum_mono_totT {sPres t1 t2 nFp : Int} (hs : 0 <= sPres) (ht : t1 <= t2) :
    jfLgNum sPres t1 nFp <= jfLgNum sPres t2 nFp := by
  unfold jfLgNum
  exact Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right ht nFp) hs

theorem jfLgNum_anti_fp {sPres totT f1 f2 : Int} (hs : 0 <= sPres) (hf : f1 <= f2) :
    jfLgNum sPres totT f2 <= jfLgNum sPres totT f1 := by
  unfold jfLgNum
  exact Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_left hf totT) hs

theorem jfLgNum_shift_frames (sPres totT nFp c : Int) :
    jfLgNum sPres (totT + c) (nFp + c) = jfLgNum sPres totT nFp := by
  unfold jfLgNum
  rw [Int.add_sub_add_right]

theorem jfLgNum_scale_frames (sPres totT nFp k : Int) :
    jfLgNum sPres (k * totT) (k * nFp) = k * jfLgNum sPres totT nFp := by
  unfold jfLgNum
  rw [<- Int.mul_sub k totT nFp, <- Int.mul_assoc sPres k (totT - nFp), Int.mul_comm sPres k]
  rw [Int.mul_assoc k sPres (totT - nFp)]

theorem jfLgNum_scale_score (sPres totT nFp k : Int) :
    jfLgNum (k * sPres) totT nFp = k * jfLgNum sPres totT nFp := by
  unfold jfLgNum
  exact Int.mul_assoc k sPres (totT - nFp)

theorem jfLgNum_add_score (s1 s2 totT nFp : Int) :
    jfLgNum (s1 + s2) totT nFp = jfLgNum s1 totT nFp + jfLgNum s2 totT nFp := by
  unfold jfLgNum
  exact Int.add_mul s1 s2 (totT - nFp)

theorem fpPenaltyNum_mono_fp {sPres f1 f2 : Int} (hs : 0 <= sPres) (hf : f1 <= f2) :
    fpPenaltyNum sPres f1 <= fpPenaltyNum sPres f2 :=
  Int.mul_le_mul_of_nonneg_left hf hs

theorem jfLgNum_sample : jfLgNum 7 10 2 = 56 := rfl

theorem fpPenaltyNum_sample : fpPenaltyNum 7 2 = 14 := rfl

theorem jfLgNum_zero_sample : jfLgNum 8 12 0 = 96 := rfl

theorem jfLgNum_half_sample : jfLgNum 5 8 4 = 20 := rfl

end PhyrefLgPenaltyMetric
