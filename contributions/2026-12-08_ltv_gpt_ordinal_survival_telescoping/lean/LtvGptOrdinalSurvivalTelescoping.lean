/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11153
  Li et al. — LTV-GPT Ordinal Survival Telescoping Sum & Any-Horizon Cumulative Monotonicity
  (20 theorems, Init-only).
-/

namespace LtvGptOrdinalSurvivalTelescoping

def binProb (sPrev sCurr : Int) : Int := sPrev - sCurr

def ltvCum3 (y1 y2 y3 : Int) : Int := y1 + y2 + y3

theorem binProb_nonneg {sPrev sCurr : Int} (h : sCurr <= sPrev) : 0 <= binProb sPrev sCurr :=
  Int.sub_nonneg_of_le h

theorem binProb_diag (s : Int) : binProb s s = 0 := by
  unfold binProb
  exact Int.sub_self s

theorem binProb_absorb (sPrev : Int) : binProb sPrev 0 = sPrev := by
  unfold binProb
  exact Int.sub_zero sPrev

theorem binProb_le_prev {sPrev sCurr : Int} (hc : 0 <= sCurr) : binProb sPrev sCurr <= sPrev := by
  unfold binProb
  have h1 := Int.sub_le_sub_left hc sPrev
  rw [Int.sub_zero] at h1
  exact h1

theorem binProb_telescope_2 (s0 s1 s2 : Int) :
    binProb s0 s1 + binProb s1 s2 = binProb s0 s2 := by
  unfold binProb
  rw [@Int.sub_eq_add_neg s0 s1, @Int.sub_eq_add_neg s1 s2]
  rw [Int.add_assoc s0 (-s1) (s1 + -s2), <- Int.add_assoc (-s1) s1 (-s2), Int.add_left_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg s0 s2]

theorem binProb_telescope_3 (s0 s1 s2 s3 : Int) :
    binProb s0 s1 + binProb s1 s2 + binProb s2 s3 = binProb s0 s3 := by
  rw [binProb_telescope_2 s0 s1 s2, binProb_telescope_2 s0 s2 s3]

theorem binProb_tail_conservation (s0 s1 s2 s3 : Int) :
    binProb s0 s1 + binProb s1 s2 + binProb s2 s3 + s3 = s0 := by
  rw [binProb_telescope_3 s0 s1 s2 s3]
  unfold binProb
  exact Int.sub_add_cancel s0 s3

theorem binProb_full_partition (tot s0 s1 s2 : Int) :
    binProb tot s0 + binProb s0 s1 + binProb s1 s2 + s2 = tot :=
  binProb_tail_conservation tot s0 s1 s2

theorem binProb_shift (sPrev sCurr c : Int) :
    binProb (sPrev + c) (sCurr + c) = binProb sPrev sCurr := by
  unfold binProb
  exact Int.add_sub_add_right sPrev c sCurr

theorem binProb_scale (k sPrev sCurr : Int) :
    binProb (k * sPrev) (k * sCurr) = k * binProb sPrev sCurr := by
  unfold binProb
  exact (Int.mul_sub k sPrev sCurr).symm

theorem binProb_mono_prev {a1 a2 b : Int} (ha : a1 <= a2) : binProb a1 b <= binProb a2 b := by
  unfold binProb
  exact Int.sub_le_sub_right ha b

theorem binProb_anti_curr {a b1 b2 : Int} (hb : b1 <= b2) : binProb a b2 <= binProb a b1 := by
  unfold binProb
  exact Int.sub_le_sub_left hb a

theorem ltvCum3_nonneg {y1 y2 y3 : Int} (h1 : 0 <= y1) (h2 : 0 <= y2) (h3 : 0 <= y3) :
    0 <= ltvCum3 y1 y2 y3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem ltvCum3_mono_step2 {y1 y2 y3 : Int} (h3 : 0 <= y3) :
    y1 + y2 <= ltvCum3 y1 y2 y3 := by
  unfold ltvCum3
  have h1 := Int.add_le_add_left h3 (y1 + y2)
  rw [Int.add_zero] at h1
  exact h1

theorem ltvCum3_scale (k y1 y2 y3 : Int) :
    ltvCum3 (k * y1) (k * y2) (k * y3) = k * ltvCum3 y1 y2 y3 := by
  unfold ltvCum3
  rw [<- Int.mul_add k y1 y2, <- Int.mul_add k (y1 + y2) y3]

theorem ltvCum3_add (a1 a2 a3 b1 b2 b3 : Int) :
    ltvCum3 (a1 + b1) (a2 + b2) (a3 + b3) = ltvCum3 a1 a2 a3 + ltvCum3 b1 b2 b3 := by
  unfold ltvCum3
  rw [Int.add_assoc (a1 + b1) (a2 + b2) (a3 + b3), Int.add_assoc a1 b1 (a2 + b2 + (a3 + b3))]
  rw [<- Int.add_assoc b1 (a2 + b2) (a3 + b3), Int.add_comm b1 (a2 + b2), Int.add_assoc (a2 + b2) b1 (a3 + b3)]
  rw [Int.add_comm a3 b3, <- Int.add_assoc b1 b3 a3, Int.add_comm (b1 + b3) a3]
  rw [<- Int.add_assoc (a2 + b2) a3 (b1 + b3), Int.add_assoc a2 b2 a3, Int.add_comm b2 a3, <- Int.add_assoc a2 a3 b2]
  rw [Int.add_assoc (a2 + a3) b2 (b1 + b3), <- Int.add_assoc a1 (a2 + a3) (b2 + (b1 + b3))]
  rw [<- Int.add_assoc a1 a2 a3, <- Int.add_assoc b2 b1 b3, Int.add_comm b2 b1]

theorem binProb_sample : binProb 12 8 = 4 := rfl

theorem telescope_sample : binProb 12 9 + binProb 9 5 + binProb 5 3 + 3 = 12 := rfl

theorem ltvCum3_sample : ltvCum3 10 20 5 = 35 := rfl

theorem binProb_zero_sample : binProb 6 6 = 0 := rfl

end LtvGptOrdinalSurvivalTelescoping
