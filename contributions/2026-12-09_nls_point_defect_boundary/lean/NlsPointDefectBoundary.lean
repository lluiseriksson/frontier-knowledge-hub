/-
  arXiv:2612.10876 — Point-Interaction NLS Boundary Trace, Krein Shift & Threshold Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace NlsPointDefectBoundary

def kreinCoeff (alpha xi : Int) : Int := alpha + xi

def traceVal (alpha xi q : Int) : Int := (alpha + xi) * q

def resThresh (c alpha : Int) : Int := (c * alpha) * (c * alpha)

def actionGap (iU mRad : Int) : Int := iU - mRad

theorem nls_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem kreinCoeff_pos {alpha xi : Int} (ha : 0 < alpha) (hx : 0 <= xi) :
    0 < kreinCoeff alpha xi := by
  unfold kreinCoeff
  have h := Int.add_le_add_left hx alpha
  rw [Int.add_zero] at h
  exact Int.lt_of_lt_of_le ha h

theorem kreinCoeff_ge_alpha {alpha xi : Int} (hx : 0 <= xi) :
    alpha <= kreinCoeff alpha xi := by
  unfold kreinCoeff
  have h := Int.add_le_add_left hx alpha
  rw [Int.add_zero] at h
  exact h

theorem kreinCoeff_mono_alpha {a1 a2 xi : Int} (ha : a1 <= a2) :
    kreinCoeff a1 xi <= kreinCoeff a2 xi :=
  Int.add_le_add_right ha xi

theorem kreinCoeff_mono_xi {alpha x1 x2 : Int} (hx : x1 <= x2) :
    kreinCoeff alpha x1 <= kreinCoeff alpha x2 :=
  Int.add_le_add_left hx alpha

theorem kreinCoeff_zero_xi (alpha : Int) : kreinCoeff alpha 0 = alpha :=
  Int.add_zero alpha

theorem traceVal_pos {alpha xi q : Int} (ha : 0 < alpha) (hx : 0 <= xi) (hq : 0 < q) :
    0 < traceVal alpha xi q :=
  Int.mul_pos (kreinCoeff_pos ha hx) hq

theorem traceVal_nonneg {alpha xi q : Int} (ha : 0 <= alpha) (hx : 0 <= xi) (hq : 0 <= q) :
    0 <= traceVal alpha xi q :=
  Int.mul_nonneg (Int.add_nonneg ha hx) hq

theorem traceVal_zero_charge (alpha xi : Int) : traceVal alpha xi 0 = 0 := by
  unfold traceVal
  rw [Int.mul_zero]

theorem traceVal_ge_free {alpha xi q : Int} (hx : 0 <= xi) (hq : 0 <= q) :
    alpha * q <= traceVal alpha xi q := by
  unfold traceVal
  exact Int.mul_le_mul_of_nonneg_right (kreinCoeff_ge_alpha hx) hq

theorem traceVal_split (alpha xi q : Int) :
    traceVal alpha xi q = alpha * q + xi * q :=
  Int.add_mul alpha xi q

theorem traceVal_scale_q (k alpha xi q : Int) :
    traceVal alpha xi (k * q) = k * traceVal alpha xi q := by
  unfold traceVal
  rw [<- Int.mul_assoc (alpha + xi) k q, Int.mul_comm (alpha + xi) k, Int.mul_assoc k (alpha + xi) q]

theorem resThresh_nonneg (c alpha : Int) : 0 <= resThresh c alpha :=
  nls_sq_nonneg (c * alpha)

theorem resThresh_even_alpha (c alpha : Int) :
    resThresh c (-alpha) = resThresh c alpha := by
  unfold resThresh
  rw [Int.mul_neg, Int.neg_mul_neg]

theorem resThresh_zero_alpha (c : Int) : resThresh c 0 = 0 := by
  unfold resThresh
  rw [Int.mul_zero, Int.mul_zero]

theorem resThresh_scale (k c alpha : Int) :
    resThresh c (k * alpha) = k * k * resThresh c alpha := by
  unfold resThresh
  rw [<- Int.mul_assoc c k alpha, Int.mul_comm c k, Int.mul_assoc k c alpha]
  rw [Int.mul_assoc k (c * alpha) (k * (c * alpha)), Int.mul_comm (c * alpha) (k * (c * alpha))]
  rw [Int.mul_assoc k (c * alpha) (c * alpha), <- Int.mul_assoc k k ((c * alpha) * (c * alpha))]

theorem resThresh_mono {c a1 a2 : Int} (hc : 0 <= c) (ha0 : 0 <= a1) (ha : a1 <= a2) :
    resThresh c a1 <= resThresh c a2 := by
  unfold resThresh
  have hm := Int.mul_le_mul_of_nonneg_left ha hc
  exact Int.mul_le_mul hm hm (Int.mul_nonneg hc ha0) (Int.mul_nonneg hc (Int.le_trans ha0 ha))

theorem actionGap_nonneg {iU mRad : Int} (h : mRad <= iU) : 0 <= actionGap iU mRad :=
  Int.sub_nonneg_of_le h

theorem actionGap_attained (mRad : Int) : actionGap mRad mRad = 0 := Int.sub_self mRad

theorem actionGap_mono {i1 i2 mRad : Int} (h : i1 <= i2) :
    actionGap i1 mRad <= actionGap i2 mRad :=
  Int.sub_le_sub_right h mRad

end NlsPointDefectBoundary
