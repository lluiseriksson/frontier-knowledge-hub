/-
  arXiv:2612.10829 — Optimal Dynamic Prevention Reserve Drift & Survival Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace DynamicPreventionRisk

def netDrift (c p : Int) : Int := c - p

def surplusStep (x c p dt claimLoss : Int) : Int := x + (c - p) * dt - claimLoss

def survMargin (fInf fX : Int) : Int := fInf - fX

def ruinRisk (fInf fX : Int) : Int := fInf - fX

theorem netDrift_nonneg {c p : Int} (hp : p <= c) : 0 <= netDrift c p :=
  Int.sub_nonneg_of_le hp

theorem netDrift_le_prem {c p : Int} (hp : 0 <= p) : netDrift c p <= c := by
  unfold netDrift
  rw [@Int.sub_eq_add_neg c p]
  have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hp) c
  rw [Int.add_zero] at h
  exact h

theorem netDrift_zero_prev (c : Int) : netDrift c 0 = c := Int.sub_zero c

theorem netDrift_max_prev (c : Int) : netDrift c c = 0 := Int.sub_self c

theorem netDrift_mono_c {c1 c2 p : Int} (hc : c1 <= c2) : netDrift c1 p <= netDrift c2 p :=
  Int.sub_le_sub_right hc p

theorem netDrift_anti_p {c p1 p2 : Int} (hp : p1 <= p2) : netDrift c p2 <= netDrift c p1 := by
  unfold netDrift
  rw [@Int.sub_eq_add_neg c p2, @Int.sub_eq_add_neg c p1]
  exact Int.add_le_add_left (Int.neg_le_neg hp) c

theorem surplusStep_ge_no_drift {x c p dt claimLoss : Int} (hp : p <= c) (hdt : 0 <= dt) :
    x - claimLoss <= surplusStep x c p dt claimLoss := by
  unfold surplusStep
  have hdr : 0 <= (c - p) * dt := Int.mul_nonneg (Int.sub_nonneg_of_le hp) hdt
  have hx := Int.add_le_add_left hdr x
  rw [Int.add_zero] at hx
  exact Int.sub_le_sub_right hx claimLoss

theorem surplusStep_le_no_claim {x c p dt claimLoss : Int} (hcl : 0 <= claimLoss) :
    surplusStep x c p dt claimLoss <= x + (c - p) * dt := by
  unfold surplusStep
  rw [@Int.sub_eq_add_neg (x + (c - p) * dt) claimLoss]
  have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hcl) (x + (c - p) * dt)
  rw [Int.add_zero] at h
  exact h

theorem surplusStep_mono_x {x1 x2 c p dt cl : Int} (hx : x1 <= x2) :
    surplusStep x1 c p dt cl <= surplusStep x2 c p dt cl :=
  Int.sub_le_sub_right (Int.add_le_add_right hx ((c - p) * dt)) cl

theorem surplusStep_mono_dt {x c p dt1 dt2 cl : Int} (hp : p <= c) (hdt : dt1 <= dt2) :
    surplusStep x c p dt1 cl <= surplusStep x c p dt2 cl :=
  Int.sub_le_sub_right (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hdt (Int.sub_nonneg_of_le hp)) x) cl

theorem surplusStep_anti_claim {x c p dt cl1 cl2 : Int} (hcl : cl1 <= cl2) :
    surplusStep x c p dt cl2 <= surplusStep x c p dt cl1 := by
  unfold surplusStep
  rw [@Int.sub_eq_add_neg (x + (c - p) * dt) cl2, @Int.sub_eq_add_neg (x + (c - p) * dt) cl1]
  exact Int.add_le_add_left (Int.neg_le_neg hcl) (x + (c - p) * dt)

theorem surplusStep_anti_prev {x c p1 p2 dt cl : Int} (hdt : 0 <= dt) (hp : p1 <= p2) :
    surplusStep x c p2 dt cl <= surplusStep x c p1 dt cl :=
  Int.sub_le_sub_right (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right (netDrift_anti_p hp) hdt) x) cl

theorem surplusStep_zero_dt (x c p cl : Int) : surplusStep x c p 0 cl = x - cl := by
  unfold surplusStep
  rw [Int.mul_zero, Int.add_zero]

theorem survMargin_nonneg {fInf fX : Int} (h : fX <= fInf) : 0 <= survMargin fInf fX :=
  Int.sub_nonneg_of_le h

theorem survMargin_pos {fInf fX : Int} (h : fX < fInf) : 0 < survMargin fInf fX :=
  Int.sub_pos.mpr h

theorem survMargin_anti_fX {fInf f1 f2 : Int} (hf : f1 <= f2) :
    survMargin fInf f2 <= survMargin fInf f1 := by
  unfold survMargin
  rw [@Int.sub_eq_add_neg fInf f2, @Int.sub_eq_add_neg fInf f1]
  exact Int.add_le_add_left (Int.neg_le_neg hf) fInf

theorem survMargin_mono_inf {i1 i2 fX : Int} (hi : i1 <= i2) :
    survMargin i1 fX <= survMargin i2 fX :=
  Int.sub_le_sub_right hi fX

theorem survMargin_zero_self (f : Int) : survMargin f f = 0 := Int.sub_self f

theorem ruinRisk_eq_survMargin (fInf fX : Int) : ruinRisk fInf fX = survMargin fInf fX := rfl

theorem survMargin_add_split (fInf fMid fX : Int) :
    survMargin fInf fX = survMargin fInf fMid + survMargin fMid fX := by
  unfold survMargin
  rw [@Int.sub_eq_add_neg fInf fX, @Int.sub_eq_add_neg fInf fMid, @Int.sub_eq_add_neg fMid fX]
  rw [Int.add_assoc fInf (-fMid) (fMid + -fX), <- Int.add_assoc (-fMid) fMid (-fX), Int.add_left_neg, Int.zero_add]

end DynamicPreventionRisk
