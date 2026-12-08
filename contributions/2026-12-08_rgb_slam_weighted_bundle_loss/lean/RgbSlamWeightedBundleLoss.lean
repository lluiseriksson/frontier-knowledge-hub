/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11255
  Hu & Han — RGB SLAM Composite Mapping Loss & Flow Residual Bounds
  (20 theorems, Init-only).
-/

namespace RgbSlamWeightedBundleLoss

def mapLoss (rho lv tau ls sigma ld : Int) : Int :=
  rho * lv + tau * ls + sigma * ld

def flowObs (aBar delta : Int) : Int := aBar + delta

def flowErrSq (aBar delta : Int) : Int := (flowObs aBar delta - aBar) * (flowObs aBar delta - aBar)

def scaleRadiusDiff (d1 f1 d2 f2 : Int) : Int := d2 * f1 - d1 * f2

theorem mapLoss_nonneg {rho lv tau ls sigma ld : Int}
    (hr : 0 <= rho) (hlv : 0 <= lv) (ht : 0 <= tau) (hls : 0 <= ls) (hs : 0 <= sigma) (hld : 0 <= ld) :
    0 <= mapLoss rho lv tau ls sigma ld :=
  Int.add_nonneg
    (Int.add_nonneg (Int.mul_nonneg hr hlv) (Int.mul_nonneg ht hls))
    (Int.mul_nonneg hs hld)

theorem mapLoss_ge_visual {rho lv tau ls sigma ld : Int}
    (ht : 0 <= tau) (hls : 0 <= ls) (hs : 0 <= sigma) (hld : 0 <= ld) :
    rho * lv <= mapLoss rho lv tau ls sigma ld := by
  unfold mapLoss
  have h1 : rho * lv <= rho * lv + tau * ls := Int.le_add_of_nonneg_right (Int.mul_nonneg ht hls)
  exact Int.le_trans h1 (Int.le_add_of_nonneg_right (Int.mul_nonneg hs hld))

theorem mapLoss_ge_smooth {rho lv tau ls sigma ld : Int}
    (hr : 0 <= rho) (hlv : 0 <= lv) (hs : 0 <= sigma) (hld : 0 <= ld) :
    tau * ls <= mapLoss rho lv tau ls sigma ld := by
  unfold mapLoss
  have h1 : tau * ls <= rho * lv + tau * ls := Int.le_add_of_nonneg_left (Int.mul_nonneg hr hlv)
  exact Int.le_trans h1 (Int.le_add_of_nonneg_right (Int.mul_nonneg hs hld))

theorem mapLoss_ge_depth {rho lv tau ls sigma ld : Int}
    (hr : 0 <= rho) (hlv : 0 <= lv) (ht : 0 <= tau) (hls : 0 <= ls) :
    sigma * ld <= mapLoss rho lv tau ls sigma ld := by
  unfold mapLoss
  exact Int.le_add_of_nonneg_left (Int.add_nonneg (Int.mul_nonneg hr hlv) (Int.mul_nonneg ht hls))

theorem mapLoss_zero_losses (rho tau sigma : Int) : mapLoss rho 0 tau 0 sigma 0 = 0 := by
  unfold mapLoss
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.add_zero, Int.add_zero]

theorem mapLoss_visual_only (rho lv : Int) : mapLoss rho lv 0 0 0 0 = rho * lv := by
  unfold mapLoss
  rw [Int.mul_zero, Int.add_zero, Int.add_zero]

theorem mapLoss_mono_lv {rho l1 l2 tau ls sigma ld : Int} (hr : 0 <= rho) (hl : l1 <= l2) :
    mapLoss rho l1 tau ls sigma ld <= mapLoss rho l2 tau ls sigma ld := by
  unfold mapLoss
  exact Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hl hr) (tau * ls)) (sigma * ld)

theorem mapLoss_mono_ld {rho lv tau ls sigma l1 l2 : Int} (hs : 0 <= sigma) (hl : l1 <= l2) :
    mapLoss rho lv tau ls sigma l1 <= mapLoss rho lv tau ls sigma l2 := by
  unfold mapLoss
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hl hs) (rho * lv + tau * ls)

theorem mapLoss_add_losses (rho lv1 lv2 tau ls1 ls2 sigma ld1 ld2 : Int) :
    mapLoss rho (lv1 + lv2) tau (ls1 + ls2) sigma (ld1 + ld2) =
    mapLoss rho lv1 tau ls1 sigma ld1 + mapLoss rho lv2 tau ls2 sigma ld2 := by
  unfold mapLoss
  rw [Int.mul_add rho lv1 lv2, Int.mul_add tau ls1 ls2, Int.mul_add sigma ld1 ld2]
  rw [Int.add_assoc (rho * lv1) (rho * lv2) (tau * ls1 + tau * ls2)]
  rw [Int.add_comm (rho * lv2) (tau * ls1 + tau * ls2)]
  rw [Int.add_assoc (tau * ls1) (tau * ls2) (rho * lv2)]
  rw [<- Int.add_assoc (rho * lv1) (tau * ls1) (tau * ls2 + rho * lv2)]
  rw [Int.add_comm (tau * ls2) (rho * lv2)]
  rw [Int.add_assoc (rho * lv1 + tau * ls1) (rho * lv2 + tau * ls2) (sigma * ld1 + sigma * ld2)]
  rw [<- Int.add_assoc (rho * lv2 + tau * ls2) (sigma * ld1) (sigma * ld2)]
  rw [Int.add_comm (rho * lv2 + tau * ls2) (sigma * ld1)]
  rw [Int.add_assoc (sigma * ld1) (rho * lv2 + tau * ls2) (sigma * ld2)]
  rw [<- Int.add_assoc (rho * lv1 + tau * ls1) (sigma * ld1) (rho * lv2 + tau * ls2 + sigma * ld2)]

theorem flowObs_residual (aBar delta : Int) : flowObs aBar delta - aBar = delta := by
  unfold flowObs
  rw [Int.add_comm aBar delta, Int.add_sub_cancel]

theorem flowErrSq_exact (aBar delta : Int) : flowErrSq aBar delta = delta * delta := by
  unfold flowErrSq
  rw [flowObs_residual]

theorem flowErrSq_nonneg (aBar delta : Int) : 0 <= flowErrSq aBar delta := by
  rw [flowErrSq_exact]
  match Int.le_total 0 delta with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg delta delta]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem flowErrSq_exact_zero (aBar : Int) : flowErrSq aBar 0 = 0 := by
  rw [flowErrSq_exact, Int.mul_zero]

theorem flowErrSq_even_delta (aBar delta : Int) : flowErrSq aBar (-delta) = flowErrSq aBar delta := by
  rw [flowErrSq_exact, flowErrSq_exact, Int.neg_mul_neg]

theorem scaleRadiusDiff_mono_depth {d1 d2 f : Int} (hf : 0 <= f) (hd : d1 <= d2) :
    0 <= scaleRadiusDiff d1 f d2 f := by
  unfold scaleRadiusDiff
  rw [<- Int.sub_mul d2 d1 f]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hd) hf

theorem scaleRadiusDiff_anti_focal {d f1 f2 : Int} (hd : 0 <= d) (hf : f1 <= f2) :
    0 <= scaleRadiusDiff d f2 d f1 := by
  unfold scaleRadiusDiff
  rw [<- Int.mul_sub d f2 f1]
  exact Int.mul_nonneg hd (Int.sub_nonneg_of_le hf)

theorem scaleRadiusDiff_scale_inv (d f c : Int) : scaleRadiusDiff d f (c * d) (c * f) = 0 := by
  unfold scaleRadiusDiff
  rw [Int.mul_assoc c d f, Int.mul_comm d (c * f), Int.mul_assoc c f d, Int.mul_comm f d]
  exact Int.sub_self (c * (d * f))

theorem mapLoss_sample : mapLoss 2 5 3 4 1 7 = 29 := rfl

theorem flowErrSq_sample : flowErrSq 10 (-3) = 9 := rfl

theorem scaleRadiusDiff_sample : scaleRadiusDiff 6 500 10 250 = 3500 := rfl

end RgbSlamWeightedBundleLoss
