/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11483
  Lewandowski et al. — Spatial Latent Ray Termination & Relative Metric Gaps
  (20 theorems, Init-only).
-/

namespace SpatialLatentRayTerminationGap

def clampZero (x : Int) : Int := if 0 <= x then x else 0

def safeDen (vv eps : Int) : Int := if eps <= vv then vv else eps

def relSqGap (d2 dMin2 : Int) : Int := d2 - dMin2

theorem clampZero_nonneg (x : Int) : 0 <= clampZero x := by
  unfold clampZero
  split
  · next h => exact h
  · exact Int.le_refl 0

theorem clampZero_ge_self (x : Int) : x <= clampZero x := by
  unfold clampZero
  split
  · exact Int.le_refl x
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem clampZero_zero : clampZero 0 = 0 := rfl

theorem clampZero_of_nonpos {x : Int} (h : x <= 0) : clampZero x = 0 := by
  unfold clampZero
  split
  · next hp => exact Int.le_antisymm h hp
  · rfl

theorem clampZero_of_nonneg {x : Int} (h : 0 <= x) : clampZero x = x := by
  unfold clampZero
  split
  · rfl
  · next hn => exact absurd h hn

theorem clampZero_mono {a b : Int} (h : a <= b) : clampZero a <= clampZero b := by
  unfold clampZero
  split
  · next ha =>
    split
    · exact h
    · next hnb => exact absurd (Int.le_trans ha h) hnb
  · split
    · next hb => exact hb
    · exact Int.le_refl 0

theorem clampZero_idem (x : Int) : clampZero (clampZero x) = clampZero x :=
  clampZero_of_nonneg (clampZero_nonneg x)

theorem safeDen_pos {eps : Int} (he : 0 < eps) (vv : Int) : 0 < safeDen vv eps := by
  unfold safeDen
  split
  · next h => exact Int.lt_of_lt_of_le he h
  · exact he

theorem safeDen_ge_eps (vv eps : Int) : eps <= safeDen vv eps := by
  unfold safeDen
  split
  · next h => exact h
  · exact Int.le_refl eps

theorem safeDen_ge_vv (vv eps : Int) : vv <= safeDen vv eps := by
  unfold safeDen
  split
  · exact Int.le_refl vv
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem safeDen_eq_vv {vv eps : Int} (h : eps <= vv) : safeDen vv eps = vv := by
  unfold safeDen
  split
  · rfl
  · next hn => exact absurd h hn

theorem safeDen_mono_vv {v1 v2 eps : Int} (h : v1 <= v2) : safeDen v1 eps <= safeDen v2 eps := by
  unfold safeDen
  split
  · next h1 =>
    split
    · exact h
    · next hn => exact absurd (Int.le_trans h1 h) hn
  · split
    · next h2 => exact h2
    · exact Int.le_refl eps

theorem relSqGap_nonneg {d2 dMin2 : Int} (h : dMin2 <= d2) : 0 <= relSqGap d2 dMin2 :=
  Int.sub_nonneg_of_le h

theorem relSqGap_min_zero (dMin2 : Int) : relSqGap dMin2 dMin2 = 0 := Int.sub_self dMin2

theorem relSqGap_mono {a b dMin2 : Int} (h : a <= b) :
    relSqGap a dMin2 <= relSqGap b dMin2 :=
  Int.sub_le_sub_right h dMin2

theorem relSqGap_shift (d2 dMin2 c : Int) :
    relSqGap (d2 + c) (dMin2 + c) = relSqGap d2 dMin2 :=
  Int.add_sub_add_right d2 c dMin2

theorem ray_ortho_cleared (yv vv : Int) (hv : ¬(vv = 0)) :
    yv * vv + (-yv) * vv = 0 := by
  have _ := hv
  rw [Int.neg_mul yv vv, Int.add_right_neg]

theorem clampZero_sample : clampZero (-5) = 0 := rfl

theorem safeDen_sample : safeDen 1 4 = 4 := rfl

theorem relSqGap_sample : relSqGap 17 5 = 12 := rfl

end SpatialLatentRayTerminationGap
