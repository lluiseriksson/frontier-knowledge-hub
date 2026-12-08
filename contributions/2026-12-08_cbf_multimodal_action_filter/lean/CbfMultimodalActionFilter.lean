/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11472
  Wu et al. — Control Barrier Function Safe Action Filter in Multimodal RL
  (20 theorems, Init-only).
-/

namespace CbfMultimodalActionFilter

def cbfMargin (dh alph h : Int) : Int := dh + alph * h

def nextBarrier (h dh : Int) : Int := h + dh

def minBarrier2 (m1 m2 : Int) : Int := if m1 <= m2 then m1 else m2

theorem cbfMargin_inv_cleared {s h dh alph : Int}
    (hs : s = 1) (hm : 0 <= cbfMargin (dh) alph h)
    (hnext : s * nextBarrier h dh = (s - alph) * h + cbfMargin dh alph h) :
    (s - alph) * h <= s * nextBarrier h dh := by
  have _ := hs
  rw [hnext]
  have ha := Int.add_le_add_left hm ((s - alph) * h)
  rw [Int.add_zero] at ha
  exact ha

theorem cbf_next_identity (h dh alph : Int) :
    nextBarrier h dh = (1 - alph) * h + cbfMargin dh alph h := by
  unfold nextBarrier cbfMargin
  rw [@Int.sub_eq_add_neg 1 alph, Int.add_mul 1 (-alph) h, Int.one_mul, Int.neg_mul alph h]
  rw [Int.add_assoc h (-(alph * h)) (dh + alph * h), Int.add_comm dh (alph * h)]
  rw [<- Int.add_assoc (-(alph * h)) (alph * h) dh, Int.add_left_neg, Int.zero_add]

theorem cbf_next_ge_decay {h dh alph : Int} (hm : 0 <= cbfMargin dh alph h) :
    (1 - alph) * h <= nextBarrier h dh := by
  rw [cbf_next_identity h dh alph]
  have ha := Int.add_le_add_left hm ((1 - alph) * h)
  rw [Int.add_zero] at ha
  exact ha

theorem cbf_next_nonneg {h dh alph : Int}
    (ha0 : alph <= 1) (hh : 0 <= h) (hm : 0 <= cbfMargin dh alph h) :
    0 <= nextBarrier h dh :=
  Int.le_trans (Int.mul_nonneg (Int.sub_nonneg_of_le ha0) hh) (cbf_next_ge_decay hm)

theorem cbfMargin_zero_dh (alph h : Int) : cbfMargin 0 alph h = alph * h := Int.zero_add _

theorem cbfMargin_at_eq (h alph : Int) : cbfMargin (-(alph * h)) alph h = 0 :=
  Int.add_left_neg (alph * h)

theorem cbfMargin_mono_dh {d1 d2 alph h : Int} (hd : d1 <= d2) :
    cbfMargin d1 alph h <= cbfMargin d2 alph h :=
  Int.add_le_add_right hd _

theorem cbfMargin_mono_h {dh alph h1 h2 : Int} (ha : 0 <= alph) (hh : h1 <= h2) :
    cbfMargin dh alph h1 <= cbfMargin dh alph h2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hh ha) dh

theorem minBarrier2_le_left (a b : Int) : minBarrier2 a b <= a := by
  unfold minBarrier2
  split
  · exact Int.le_refl a
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem minBarrier2_le_right (a b : Int) : minBarrier2 a b <= b := by
  unfold minBarrier2
  split
  · next h => exact h
  · exact Int.le_refl b

theorem minBarrier2_glb {a b d : Int} (ha : d <= a) (hb : d <= b) : d <= minBarrier2 a b := by
  unfold minBarrier2
  split
  · exact ha
  · exact hb

theorem minBarrier2_comm (a b : Int) : minBarrier2 a b = minBarrier2 b a := by
  unfold minBarrier2
  split
  · next h1 =>
    split
    · next h2 => exact Int.le_antisymm h1 h2
    · rfl
  · next hn1 =>
    split
    · rfl
    · next hn2 => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hn1)) hn2

theorem minBarrier2_idem (a : Int) : minBarrier2 a a = a := by
  unfold minBarrier2
  split <;> rfl

theorem minBarrier2_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    0 <= minBarrier2 a b :=
  minBarrier2_glb ha hb

theorem minBarrier2_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    minBarrier2 a1 b1 <= minBarrier2 a2 b2 :=
  minBarrier2_glb (Int.le_trans (minBarrier2_le_left a1 b1) ha) (Int.le_trans (minBarrier2_le_right a1 b1) hb)

theorem cbf_fallback_preserves_pos {h dh alph delta : Int}
    (ha0 : alph <= 1) (hh : 0 <= h) (hd : 0 <= delta) (hf : delta <= cbfMargin dh alph h) :
    0 <= nextBarrier h dh :=
  cbf_next_nonneg ha0 hh (Int.le_trans hd hf)

theorem nextBarrier_zero_dh (h : Int) : nextBarrier h 0 = h := Int.add_zero h

theorem cbfMargin_sample : cbfMargin (-1) 2 3 = 5 := rfl

theorem nextBarrier_sample : nextBarrier 10 (-3) = 7 := rfl

theorem minBarrier2_sample : minBarrier2 5 2 = 2 := rfl

end CbfMultimodalActionFilter
