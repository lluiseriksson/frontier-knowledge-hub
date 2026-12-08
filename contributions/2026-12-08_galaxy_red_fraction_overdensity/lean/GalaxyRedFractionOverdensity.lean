/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11239
  Chen, Aguerri, del Burgo & Zarattini — Completeness-Weighted Quenching Bounds
  (20 theorems, Init-only).
-/

namespace GalaxyRedFractionOverdensity

def wPair (wv ws : Int) : Int := wv * ws

def wRedNum (w1 r1 w2 r2 : Int) : Int := w1 * r1 + w2 * r2

def wTot (w1 w2 : Int) : Int := w1 + w2

def overdensNum (sig sigBar : Int) : Int := sig - sigBar

theorem wRedNum_nonneg {w1 w2 r1 r2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hr1 : 0 <= r1) (hr2 : 0 <= r2) :
    0 <= wRedNum w1 r1 w2 r2 :=
  Int.add_nonneg (Int.mul_nonneg hw1 hr1) (Int.mul_nonneg hw2 hr2)

theorem wRedNum_le_wTot {w1 w2 r1 r2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hr1 : r1 <= 1) (hr2 : r2 <= 1) :
    wRedNum w1 r1 w2 r2 <= wTot w1 w2 := by
  unfold wRedNum wTot
  have h1 : w1 * r1 <= w1 * 1 := Int.mul_le_mul_of_nonneg_left hr1 hw1
  have h2 : w2 * r2 <= w2 * 1 := Int.mul_le_mul_of_nonneg_left hr2 hw2
  rw [Int.mul_one] at h1 h2
  exact Int.add_le_add h1 h2

theorem wRedNum_all_red (w1 w2 : Int) : wRedNum w1 1 w2 1 = wTot w1 w2 := by
  unfold wRedNum wTot
  rw [Int.mul_one, Int.mul_one]

theorem wRedNum_none_red (w1 w2 : Int) : wRedNum w1 0 w2 0 = 0 := by
  unfold wRedNum
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem wRedNum_symm (w1 r1 w2 r2 : Int) : wRedNum w1 r1 w2 r2 = wRedNum w2 r2 w1 r1 :=
  Int.add_comm (w1 * r1) (w2 * r2)

theorem wPair_nonneg {wv ws : Int} (hv : 0 <= wv) (hs : 0 <= ws) : 0 <= wPair wv ws :=
  Int.mul_nonneg hv hs

theorem wPair_mono_v {v1 v2 ws : Int} (hv : v1 <= v2) (hs : 0 <= ws) :
    wPair v1 ws <= wPair v2 ws :=
  Int.mul_le_mul_of_nonneg_right hv hs

theorem wPair_mono_s {wv s1 s2 : Int} (hv : 0 <= wv) (hs : s1 <= s2) :
    wPair wv s1 <= wPair wv s2 :=
  Int.mul_le_mul_of_nonneg_left hs hv

theorem wTot_nonneg {w1 w2 : Int} (h1 : 0 <= w1) (h2 : 0 <= w2) : 0 <= wTot w1 w2 :=
  Int.add_nonneg h1 h2

theorem wTot_comm (w1 w2 : Int) : wTot w1 w2 = wTot w2 w1 :=
  Int.add_comm w1 w2

theorem overdensNum_ge_neg_mean {sig sigBar : Int} (h : 0 <= sig) :
    -sigBar <= overdensNum sig sigBar := by
  unfold overdensNum
  have h2 := Int.sub_le_sub_right h sigBar
  rw [Int.zero_sub] at h2
  exact h2

theorem overdensNum_plus_mean (sig sigBar : Int) : overdensNum sig sigBar + sigBar = sig :=
  Int.sub_add_cancel sig sigBar

theorem overdensNum_mean_eq (sigBar : Int) : overdensNum sigBar sigBar = 0 :=
  Int.sub_self sigBar

theorem overdensNum_zero_density (sigBar : Int) : overdensNum 0 sigBar = -sigBar :=
  Int.zero_sub sigBar

theorem overdensNum_nonneg_rich {sig sigBar : Int} (h : sigBar <= sig) :
    0 <= overdensNum sig sigBar :=
  Int.sub_nonneg_of_le h

theorem overdensNum_nonpos_void {sig sigBar : Int} (h : sig <= sigBar) :
    overdensNum sig sigBar <= 0 :=
  Int.sub_nonpos_of_le h

theorem overdensNum_mono_sig {s1 s2 sigBar : Int} (h : s1 <= s2) :
    overdensNum s1 sigBar <= overdensNum s2 sigBar :=
  Int.sub_le_sub_right h sigBar

theorem overdensNum_shift (sig sigBar c : Int) :
    overdensNum (sig + c) (sigBar + c) = overdensNum sig sigBar :=
  Int.add_sub_add_right sig c sigBar

theorem wRedNum_sample : wRedNum 6 1 5 0 = 6 := rfl

theorem overdensNum_sample : overdensNum 12 5 = 7 := rfl

end GalaxyRedFractionOverdensity
