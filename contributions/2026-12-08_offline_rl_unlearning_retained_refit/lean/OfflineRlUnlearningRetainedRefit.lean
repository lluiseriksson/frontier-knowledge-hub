/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11626
  Islam & Islam — Auditing Offline RL Unlearning Against Retained-Data Refit
  (20 theorems, Init-only).
-/

namespace OfflineRlUnlearningRetainedRefit

def retainedPart (aD aF : Int) : Int := aD - aF

def regDiag (aR lam : Int) : Int := aR + lam

def lstdTwoFactor (aF w bF : Int) : Int := aF * w - bF

def suppressGap (bWr tau : Int) : Int := bWr - tau

theorem retainedPart_add_forget (aD aF : Int) :
    retainedPart aD aF + aF = aD :=
  Int.sub_add_cancel aD aF

theorem retainedPart_zero_forget (aD : Int) :
    retainedPart aD 0 = aD :=
  Int.sub_zero aD

theorem retainedPart_all_forget (aD : Int) :
    retainedPart aD aD = 0 :=
  Int.sub_self aD

theorem retainedPart_mono_D {d1 d2 f : Int} (h : d1 <= d2) :
    retainedPart d1 f <= retainedPart d2 f :=
  Int.sub_le_sub_right h f

theorem retainedPart_anti_F {d f1 f2 : Int} (h : f1 <= f2) :
    retainedPart d f2 <= retainedPart d f1 :=
  Int.sub_le_sub_left h d

theorem regDiag_ge_aR {aR lam : Int} (hl : 0 <= lam) :
    aR <= regDiag aR lam := by
  unfold regDiag
  have h := Int.add_le_add_left hl aR
  rw [Int.add_zero] at h
  exact h

theorem regDiag_pos {aR lam : Int} (ha : 0 <= aR) (hl : 0 < lam) :
    0 < regDiag aR lam := by
  unfold regDiag
  have h := Int.add_lt_add_left hl aR
  rw [Int.add_zero] at h
  exact Int.lt_of_le_of_lt ha h

theorem lstdTwoFactor_zero_forget (w : Int) : lstdTwoFactor 0 w 0 = 0 := by
  unfold lstdTwoFactor
  rw [Int.zero_mul, Int.sub_zero]

theorem lstdTwoFactor_exact_balance (aF w : Int) :
    lstdTwoFactor aF w (aF * w) = 0 :=
  Int.sub_self (aF * w)

theorem lstd_one_dim_factor_identity (aD aF bD bF lam w wr : Int)
    (hFull : (aD + lam) * w = bD)
    (hRet : ((aD - aF) + lam) * wr = bD - bF) :
    ((aD - aF) + lam) * (wr - w) = lstdTwoFactor aF w bF := by
  unfold lstdTwoFactor
  rw [Int.mul_sub, hRet]
  have hid : ((aD - aF) + lam) * w = (aD + lam) * w - aF * w := by
    rw [@Int.sub_eq_add_neg aD aF, Int.add_assoc aD (-aF) lam, Int.add_comm (-aF) lam]
    rw [<- Int.add_assoc aD lam (-aF), Int.add_mul (aD + lam) (-aF) w, Int.neg_mul]
    rw [<- @Int.sub_eq_add_neg ((aD + lam) * w) (aF * w)]
  rw [hid, hFull]
  rw [@Int.sub_eq_add_neg bD bF, @Int.sub_eq_add_neg (bD + -bF) (bD - aF * w)]
  rw [@Int.sub_eq_add_neg bD (aF * w), Int.neg_add, Int.neg_neg]
  rw [Int.add_comm (-bD) (aF * w), Int.add_assoc bD (-bF) (aF * w + -bD)]
  rw [Int.add_comm (-bF) (aF * w + -bD), Int.add_assoc (aF * w) (-bD) (-bF)]
  rw [<- Int.add_assoc bD (aF * w) (-bD + -bF)]
  rw [Int.add_comm bD (aF * w), Int.add_assoc (aF * w) bD (-bD + -bF)]
  rw [<- Int.add_assoc bD (-bD) (-bF), Int.add_right_neg, Int.zero_add]
  exact (@Int.sub_eq_add_neg (aF * w) bF).symm

theorem suppressGap_nonneg {bWr tau : Int} (h : tau <= bWr) : 0 <= suppressGap bWr tau :=
  Int.sub_nonneg_of_le h

theorem suppressGap_anti_tau {bWr t1 t2 : Int} (h : t1 <= t2) :
    suppressGap bWr t2 <= suppressGap bWr t1 :=
  Int.sub_le_sub_left h bWr

theorem suppressGap_mono_b {b1 b2 tau : Int} (h : b1 <= b2) :
    suppressGap b1 tau <= suppressGap b2 tau :=
  Int.sub_le_sub_right h tau

theorem suppress_cauchy_1d (dw u : Int) :
    (dw * u) * (dw * u) = (dw * dw) * (u * u) := by
  rw [<- Int.mul_assoc (dw * u) dw u, Int.mul_assoc dw u dw, Int.mul_comm u dw,
      <- Int.mul_assoc dw dw u, Int.mul_assoc (dw * dw) u u]

theorem rl_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem suppressGap_sq_nonneg (bWr tau : Int) :
    0 <= suppressGap bWr tau * suppressGap bWr tau :=
  rl_sq_nonneg _

theorem retainedPart_sample : retainedPart 10 3 = 7 := rfl

theorem regDiag_sample : regDiag 7 2 = 9 := rfl

theorem lstdTwoFactor_sample : lstdTwoFactor 3 4 5 = 7 := rfl

theorem suppressGap_sample : suppressGap 9 2 = 7 := rfl

end OfflineRlUnlearningRetainedRefit
