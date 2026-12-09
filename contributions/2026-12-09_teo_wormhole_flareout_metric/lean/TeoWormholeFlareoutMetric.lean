/-
  arXiv:2612.10916 — Rotating Teo Wormhole Papapetrou Determinant & Throat Flare-Out Inequalities
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace TeoWormholeFlareoutMetric

def metricDet (gTT gPP gTP : Int) : Int := gTT * gPP - gTP * gTP

def teoNegDet (nSq gPP : Int) : Int := nSq * gPP

def teoGtt (n w gPP : Int) : Int := -(n * n) + w * w * gPP

def flareNum (b bR r : Int) : Int := b - bR * r

def flareThroatDen (b : Int) : Int := 2 * (b * b)

theorem wh_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem teo_metric_det_id (n w gPP : Int) :
    metricDet (teoGtt n w gPP) gPP (-w * gPP) = -teoNegDet (n * n) gPP := by
  unfold metricDet teoGtt teoNegDet
  rw [Int.add_mul (-(n * n)) (w * w * gPP) gPP, Int.neg_mul, Int.neg_mul w gPP, Int.neg_mul_neg]
  have hf : w * w * gPP * gPP = (w * gPP) * (w * gPP) := by
    rw [Int.mul_assoc w gPP (w * gPP), Int.mul_comm gPP (w * gPP), Int.mul_assoc w gPP gPP]
    rw [<- Int.mul_assoc w w (gPP * gPP), <- Int.mul_assoc (w * w) gPP gPP]
  rw [hf, Int.add_sub_cancel]

theorem teo_det_nonpos {n w gPP : Int} (hg : 0 <= gPP) :
    metricDet (teoGtt n w gPP) gPP (-w * gPP) <= 0 := by
  rw [teo_metric_det_id]
  exact Int.neg_nonpos_of_nonneg (Int.mul_nonneg (wh_sq_nonneg n) hg)

theorem teo_det_strict_neg {n w gPP : Int} (hn : 0 < n) (hg : 0 < gPP) :
    metricDet (teoGtt n w gPP) gPP (-w * gPP) < 0 := by
  rw [teo_metric_det_id]
  unfold teoNegDet
  have h := Int.add_lt_add_right (Int.mul_pos (Int.mul_pos hn hn) hg) (-(n * n * gPP))
  rw [Int.zero_add, Int.add_right_neg] at h
  exact h

theorem teo_det_static (n gPP : Int) :
    metricDet (teoGtt n 0 gPP) gPP 0 = -(n * n * gPP) := by
  have h := teo_metric_det_id n 0 gPP
  rw [Int.neg_zero, Int.zero_mul] at h
  exact h

theorem teoGtt_zero_spin (n gPP : Int) : teoGtt n 0 gPP = -(n * n) := by
  unfold teoGtt
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem teoGtt_even_spin (n w gPP : Int) : teoGtt n (-w) gPP = teoGtt n w gPP := by
  unfold teoGtt
  rw [Int.neg_mul_neg]

theorem teoGtt_mono_spinSq {n w1 w2 gPP : Int} (hg : 0 <= gPP) (hw : w1 * w1 <= w2 * w2) :
    teoGtt n w1 gPP <= teoGtt n w2 gPP := by
  unfold teoGtt
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hw hg) (-(n * n))

theorem metricDet_lorentz_nonpos {gTT gPP : Int} (ht : gTT <= 0) (hp : 0 <= gPP) (gTP : Int) :
    metricDet gTT gPP gTP <= 0 := by
  unfold metricDet
  have h1 : gTT * gPP <= 0 := Int.mul_nonpos_of_nonpos_of_nonneg ht hp
  have h2 := Int.sub_le_sub h1 (wh_sq_nonneg gTP)
  rw [Int.sub_zero] at h2
  exact h2

theorem metricDet_diag (gTT gPP : Int) : metricDet gTT gPP 0 = gTT * gPP := by
  unfold metricDet
  rw [Int.mul_zero, Int.sub_zero]

theorem metricDet_neg_gTP (gTT gPP gTP : Int) : metricDet gTT gPP (-gTP) = metricDet gTT gPP gTP := by
  unfold metricDet
  rw [Int.neg_mul_neg]

theorem flareNum_at_throat (b bR : Int) : flareNum b bR b = b * (1 - bR) := by
  unfold flareNum
  rw [Int.mul_sub b 1 bR, Int.mul_one, Int.mul_comm b bR]

theorem flareNum_throat_pos {b bR : Int} (hb : 0 < b) (hbr : bR < 1) :
    0 < flareNum b bR b := by
  rw [flareNum_at_throat]
  exact Int.mul_pos hb (Int.sub_pos.mpr hbr)

theorem flareNum_throat_nonneg {b bR : Int} (hb : 0 <= b) (hbr : bR <= 1) :
    0 <= flareNum b bR b := by
  rw [flareNum_at_throat]
  exact Int.mul_nonneg hb (Int.sub_nonneg_of_le hbr)

theorem flareNum_const_b (b : Int) : flareNum b 0 b = b := by
  unfold flareNum
  rw [Int.zero_mul, Int.sub_zero]

theorem flareNum_mono_b {b1 b2 bR r : Int} (h : b1 <= b2) :
    flareNum b1 bR r <= flareNum b2 bR r :=
  Int.sub_le_sub_right h (bR * r)

theorem flareNum_anti_bR {b x1 x2 r : Int} (hr : 0 <= r) (hx : x1 <= x2) :
    flareNum b x2 r <= flareNum b x1 r := by
  unfold flareNum
  rw [@Int.sub_eq_add_neg b (x2 * r), @Int.sub_eq_add_neg b (x1 * r)]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_right hx hr)) b

theorem flareThroatDen_nonneg (b : Int) : 0 <= flareThroatDen b :=
  Int.mul_nonneg (by decide : (0 : Int) <= 2) (wh_sq_nonneg b)

theorem flareThroatDen_pos {b : Int} (hb : 0 < b) : 0 < flareThroatDen b :=
  Int.mul_pos (by decide : (0 : Int) < 2) (Int.mul_pos hb hb)

theorem flareThroatDen_even (b : Int) : flareThroatDen (-b) = flareThroatDen b := by
  unfold flareThroatDen
  rw [Int.neg_mul_neg]

end TeoWormholeFlareoutMetric
