/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11458
  Wu et al. — ACUC-FM Linear Flow Interpolation & Velocity Invariance
  (20 theorems, Init-only).
-/

namespace FlowMatchingLinearPathInvariance

def zTau (tau eps y : Int) : Int := (1 - tau) * eps + tau * y

def fmLoss2 (vPred y eps : Int) : Int := (vPred - (y - eps)) * (vPred - (y - eps))

theorem fm_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem zTau_at_zero (eps y : Int) : zTau 0 eps y = eps := by
  unfold zTau
  rw [Int.sub_zero, Int.one_mul, Int.zero_mul, Int.add_zero]

theorem zTau_at_one (eps y : Int) : zTau 1 eps y = y := by
  unfold zTau
  rw [Int.sub_self, Int.zero_mul, Int.zero_add, Int.one_mul]

theorem zTau_const (tau c : Int) : zTau tau c c = c := by
  unfold zTau
  rw [<- Int.add_mul (1 - tau) tau c, @Int.sub_eq_add_neg 1 tau]
  rw [Int.add_assoc 1 (-tau) tau, Int.add_left_neg, Int.add_zero, Int.one_mul]

theorem zTau_disp (tau eps y : Int) : zTau tau eps y - eps = tau * (y - eps) := by
  unfold zTau
  rw [@Int.sub_eq_add_neg 1 tau, Int.add_mul 1 (-tau) eps, Int.one_mul, Int.neg_mul tau eps]
  rw [Int.add_assoc eps (-(tau * eps)) (tau * y), Int.add_comm (-(tau * eps)) (tau * y)]
  rw [Int.add_comm eps (tau * y + -(tau * eps)), Int.add_sub_cancel]
  rw [@Int.sub_eq_add_neg y eps, @Int.mul_add tau y (-eps), Int.mul_neg tau eps]

theorem zTau_step_diff (t1 t2 eps y : Int) :
    zTau t2 eps y - zTau t1 eps y = (t2 - t1) * (y - eps) := by
  have h1 : zTau t2 eps y - zTau t1 eps y = (zTau t2 eps y - eps) - (zTau t1 eps y - eps) := by
    have hc := Int.add_sub_add_right (zTau t2 eps y) (-eps) (zTau t1 eps y)
    rw [<- @Int.sub_eq_add_neg (zTau t2 eps y) eps, <- @Int.sub_eq_add_neg (zTau t1 eps y) eps] at hc
    exact hc.symm
  rw [h1, zTau_disp t2 eps y, zTau_disp t1 eps y, <- Int.sub_mul t2 t1 (y - eps)]

theorem zTau_lower {tau eps y : Int} (h0 : 0 <= tau) (h1 : tau <= 1) (hey : eps <= y) :
    eps <= zTau tau eps y := by
  have hd : 0 <= zTau tau eps y - eps := by
    rw [zTau_disp]
    exact Int.mul_nonneg h0 (Int.sub_nonneg_of_le hey)
  have ha := Int.add_le_add_right hd eps
  rw [Int.zero_add, Int.sub_add_cancel] at ha
  have _ := h1
  exact ha

theorem zTau_upper {tau eps y : Int} (h0 : 0 <= tau) (h1 : tau <= 1) (hey : eps <= y) :
    zTau tau eps y <= y := by
  unfold zTau
  have hnn : 0 <= 1 - tau := Int.sub_nonneg_of_le h1
  have hm : (1 - tau) * eps <= (1 - tau) * y := Int.mul_le_mul_of_nonneg_left hey hnn
  have ha := Int.add_le_add_right hm (tau * y)
  rw [<- Int.add_mul (1 - tau) tau y, @Int.sub_eq_add_neg 1 tau, Int.add_assoc 1 (-tau) tau, Int.add_left_neg, Int.add_zero, Int.one_mul] at ha
  have _ := h0
  exact ha

theorem zTau_mono_tau {t1 t2 eps y : Int} (ht : t1 <= t2) (hey : eps <= y) :
    zTau t1 eps y <= zTau t2 eps y := by
  have hd : 0 <= zTau t2 eps y - zTau t1 eps y := by
    rw [zTau_step_diff]
    exact Int.mul_nonneg (Int.sub_nonneg_of_le ht) (Int.sub_nonneg_of_le hey)
  exact Int.le_of_sub_nonneg hd

theorem zTau_mono_eps {tau e1 e2 y : Int} (h1 : tau <= 1) (he : e1 <= e2) :
    zTau tau e1 y <= zTau tau e2 y :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left he (Int.sub_nonneg_of_le h1)) (tau * y)

theorem zTau_mono_y {tau eps y1 y2 : Int} (h0 : 0 <= tau) (hy : y1 <= y2) :
    zTau tau eps y1 <= zTau tau eps y2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hy h0) ((1 - tau) * eps)

theorem zTau_flip_tau (tau eps y : Int) : zTau (1 - tau) eps y = zTau tau y eps := by
  unfold zTau
  rw [Int.add_comm ((1 - (1 - tau)) * eps) ((1 - tau) * y)]
  have hs : 1 - (1 - tau) = tau := by
    rw [@Int.sub_eq_add_neg 1 tau, @Int.sub_eq_add_neg 1 (1 + -tau), @Int.neg_add 1 (-tau), Int.neg_neg]
    rw [<- Int.add_assoc 1 (-1) tau, Int.add_right_neg, Int.zero_add]
  rw [hs]

theorem fmLoss2_nonneg (vPred y eps : Int) : 0 <= fmLoss2 vPred y eps := fm_sq_nonneg _

theorem fmLoss2_zero_exact (y eps : Int) : fmLoss2 (y - eps) y eps = 0 := by
  unfold fmLoss2
  rw [Int.sub_self, Int.mul_zero]

theorem fmLoss2_shift (vPred y eps c : Int) :
    fmLoss2 vPred (y + c) (eps + c) = fmLoss2 vPred y eps := by
  unfold fmLoss2
  rw [Int.add_sub_add_right y c eps]

theorem fmLoss2_even_err (y eps e : Int) :
    fmLoss2 ((y - eps) + e) y eps = fmLoss2 ((y - eps) - e) y eps := by
  unfold fmLoss2
  rw [Int.add_comm (y - eps) e, Int.add_sub_cancel]
  rw [@Int.sub_eq_add_neg (y - eps) e, Int.add_comm (y - eps) (-e), Int.add_sub_cancel]
  exact (Int.neg_mul_neg e e).symm

theorem zTau_sample0 : zTau 0 3 9 = 3 := rfl

theorem zTau_sample1 : zTau 1 3 9 = 9 := rfl

theorem fmLoss2_sample_zero : fmLoss2 6 9 3 = 0 := rfl

theorem fmLoss2_sample_pos : fmLoss2 8 9 3 = 4 := rfl

end FlowMatchingLinearPathInvariance
