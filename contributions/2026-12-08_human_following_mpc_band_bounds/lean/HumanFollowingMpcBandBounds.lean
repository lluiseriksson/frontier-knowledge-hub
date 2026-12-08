/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11313
  Chidananda — Human-Following MPC Corridor & Pinhole Projection Bounds
  (20 theorems, Init-only).
-/

namespace HumanFollowingMpcBandBounds

def corrMin (dp dr : Int) : Int := dp + dr

def corrMax (dp dr ds : Int) : Int := dp + dr + ds

def pinholeNum (u cx d : Int) : Int := (u - cx) * d

theorem corrMax_ge_min {dp dr ds : Int} (hs : 0 <= ds) : corrMin dp dr <= corrMax dp dr ds := by
  unfold corrMin corrMax
  have h := Int.add_le_add_left hs (dp + dr)
  rw [Int.add_zero] at h
  exact h

theorem corr_width_eq_ds (dp dr ds : Int) : corrMax dp dr ds - corrMin dp dr = ds := by
  unfold corrMax corrMin
  rw [Int.add_comm (dp + dr) ds, Int.add_sub_cancel]

theorem corrMin_nonneg {dp dr : Int} (hp : 0 <= dp) (hr : 0 <= dr) : 0 <= corrMin dp dr :=
  Int.add_nonneg hp hr

theorem corrMax_nonneg {dp dr ds : Int} (hp : 0 <= dp) (hr : 0 <= dr) (hs : 0 <= ds) :
    0 <= corrMax dp dr ds :=
  Int.add_nonneg (Int.add_nonneg hp hr) hs

theorem corrMin_mono_dp {p1 p2 dr : Int} (h : p1 <= p2) : corrMin p1 dr <= corrMin p2 dr :=
  Int.add_le_add_right h dr

theorem corrMax_mono_ds {dp dr s1 s2 : Int} (h : s1 <= s2) :
    corrMax dp dr s1 <= corrMax dp dr s2 := Int.add_le_add_left h (dp + dr)

theorem pinholeNum_center (cx d : Int) : pinholeNum cx cx d = 0 := by
  unfold pinholeNum
  rw [Int.sub_self, Int.zero_mul]

theorem pinholeNum_zero_depth (u cx : Int) : pinholeNum u cx 0 = 0 :=
  Int.mul_zero (u - cx)

theorem pinholeNum_nonneg {u cx d : Int} (hu : cx <= u) (hd : 0 <= d) :
    0 <= pinholeNum u cx d :=
  Int.mul_nonneg (Int.sub_nonneg_of_le hu) hd

theorem pinholeNum_nonpos {u cx d : Int} (hu : u <= cx) (hd : 0 <= d) :
    pinholeNum u cx d <= 0 :=
  Int.mul_nonpos_of_nonpos_of_nonneg (Int.sub_nonpos_of_le hu) hd

theorem pinholeNum_mono_u {u1 u2 cx d : Int} (hu : u1 <= u2) (hd : 0 <= d) :
    pinholeNum u1 cx d <= pinholeNum u2 cx d :=
  Int.mul_le_mul_of_nonneg_right (Int.sub_le_sub_right hu cx) hd

theorem pinholeNum_mono_d {u cx d1 d2 : Int} (hu : cx <= u) (hd : d1 <= d2) :
    pinholeNum u cx d1 <= pinholeNum u cx d2 :=
  Int.mul_le_mul_of_nonneg_left hd (Int.sub_nonneg_of_le hu)

theorem pinholeNum_shift (u cx s d : Int) : pinholeNum (u + s) (cx + s) d = pinholeNum u cx d := by
  unfold pinholeNum
  rw [Int.add_sub_add_right u s cx]

theorem mpcStage_nonneg {gam j : Int} (hg : 0 <= gam) (hj : 0 <= j) : 0 <= gam * j :=
  Int.mul_nonneg hg hj

theorem corrMax_zero_ds (dp dr : Int) : corrMax dp dr 0 = corrMin dp dr := Int.add_zero _

theorem pinholeNum_add_depth (u cx d1 d2 : Int) :
    pinholeNum u cx (d1 + d2) = pinholeNum u cx d1 + pinholeNum u cx d2 :=
  Int.mul_add (u - cx) d1 d2

theorem corrMin_sample : corrMin 3 2 = 5 := rfl

theorem corrMax_sample : corrMax 3 2 4 = 9 := rfl

theorem pinholeNum_sample : pinholeNum 360 320 3 = 120 := rfl

theorem pinholeNum_center_sample : pinholeNum 320 320 5 = 0 := rfl

end HumanFollowingMpcBandBounds
