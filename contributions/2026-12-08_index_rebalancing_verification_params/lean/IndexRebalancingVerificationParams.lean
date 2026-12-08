/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11507
  Qureshi & Blanchet — Forecasting Index Rebalancing Equilibrium Parameters
  (20 theorems, Init-only).
-/

namespace IndexRebalancingVerificationParams

def psiVal (s hs as : Int) : Int := s * hs + as

def sepOrder (ci s th mi : Int) : Int := ci + s * (th - mi)

def critPolyC (r : Int) : Int := r * r - 4 * r + 2

def critPoly0 (r : Int) : Int := 2 * r * r - 6 * r + 1

def mPlus (eta0 lam3 p q r : Int) : Int := eta0 + lam3 + p + q + 2 * r

def mMinus (eta0 lam1 p q : Int) : Int := eta0 + lam1 + p - q

theorem psiVal_zero_s (hs as : Int) : psiVal 0 hs as = as := by
  unfold psiVal
  rw [Int.zero_mul, Int.zero_add]

theorem psiVal_zero_hs (s as : Int) : psiVal s 0 as = as := by
  unfold psiVal
  rw [Int.mul_zero, Int.zero_add]

theorem psiVal_nonneg {s hs as : Int} (hs0 : 0 <= s) (hh : 0 <= hs) (ha : 0 <= as) :
    0 <= psiVal s hs as :=
  Int.add_nonneg (Int.mul_nonneg hs0 hh) ha

theorem psiVal_mono_s {s1 s2 hs as : Int} (hs12 : s1 <= s2) (hh : 0 <= hs) :
    psiVal s1 hs as <= psiVal s2 hs as :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right hs12 hh) as

theorem psiVal_root_sign {s hs as : Int} (hroot : psiVal s hs as = 0) (hsPos : 0 < s) (hh : 0 <= hs) :
    as <= 0 := by
  unfold psiVal at hroot
  have h1 : s * hs = -as := by
    have ha := congrArg (fun x => x - as) hroot
    rw [Int.zero_sub, Int.add_sub_cancel] at ha
    exact ha
  have hnn : 0 <= s * hs := Int.mul_nonneg (Int.le_of_lt hsPos) hh
  rw [h1] at hnn
  have h2 := Int.neg_le_neg hnn
  rw [Int.neg_zero, Int.neg_neg] at h2
  exact h2

theorem sepOrder_zero_diff (ci s th : Int) : sepOrder ci s th th = ci := by
  unfold sepOrder
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem sepOrder_zero_s (ci th mi : Int) : sepOrder ci 0 th mi = ci := by
  unfold sepOrder
  rw [Int.zero_mul, Int.add_zero]

theorem sepOrder_recover (ci th mi : Int) : sepOrder ci 1 th mi - ci = th - mi := by
  unfold sepOrder
  rw [Int.one_mul, Int.add_comm ci (th - mi), Int.add_sub_cancel]

theorem sepOrder_mono_th {ci s t1 t2 mi : Int} (hs : 0 <= s) (h : t1 <= t2) :
    sepOrder ci s t1 mi <= sepOrder ci s t2 mi :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right h mi) hs) ci

theorem critPolyC_at_two : critPolyC 2 = -2 := rfl

theorem critPolyC_at_zero : critPolyC 0 = 2 := rfl

theorem critPoly0_at_zero : critPoly0 0 = 1 := rfl

theorem critPoly0_at_three : critPoly0 3 = 1 := rfl

theorem critPoly0_bracket_pos : 0 < critPoly0 0 := by decide

theorem critPoly0_bracket_neg : critPoly0 1 < 0 := by decide

theorem critPolyC_bracket_pos : 0 < critPolyC 0 := by decide

theorem critPolyC_bracket_neg : critPolyC 1 < 0 := by decide

theorem mDiff_nonneg {eta0 lam1 lam3 p q r : Int}
    (hl : lam1 <= lam3) (hq : 0 <= q) (hr : 0 <= r) :
    mMinus eta0 lam1 p q <= mPlus eta0 lam3 p q r := by
  unfold mMinus mPlus
  have h1 : eta0 + lam1 + p <= eta0 + lam3 + p :=
    Int.add_le_add_right (Int.add_le_add_left hl eta0) p
  have h2 : -q <= q := Int.le_trans (Int.neg_nonpos_of_nonneg hq) hq
  have h3 : eta0 + lam1 + p - q <= eta0 + lam3 + p + q := by
    rw [@Int.sub_eq_add_neg (eta0 + lam1 + p) q]
    exact Int.add_le_add h1 h2
  have h4 : 0 <= 2 * r := Int.mul_nonneg (by decide) hr
  have h5 := Int.add_le_add h3 h4
  rw [Int.add_zero] at h5
  exact h5

theorem psiVal_sample : psiVal 2 3 (-6) = 0 := rfl

theorem sepOrder_sample : sepOrder 4 2 10 3 = 18 := rfl

end IndexRebalancingVerificationParams
