/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11147
  Alimoussa & El Kaid — DUEL Mahalanobis Schur-Complement Rank-1 Update Identity
  (20 theorems, Init-only).
-/

namespace DuelMahalanobisSchurGain

def schurDet (ss fs ff : Int) : Int := ss * ff - fs * fs

def condMeanNum (ss fs dps dpf : Int) : Int := ss * dpf - fs * dps

def mahalanobis2Num (ss fs ff dps dpf : Int) : Int :=
  ff * (dps * dps) - 2 * (fs * (dps * dpf)) + ss * (dpf * dpf)

theorem dl_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem schurDet_diag (ss ff : Int) : schurDet ss 0 ff = ss * ff := by
  unfold schurDet
  rw [Int.mul_zero 0, Int.sub_zero]

theorem schurDet_symm (ss fs ff : Int) : schurDet ff fs ss = schurDet ss fs ff := by
  unfold schurDet
  rw [Int.mul_comm ff ss]

theorem schurDet_even_fs (ss fs ff : Int) : schurDet ss (-fs) ff = schurDet ss fs ff := by
  unfold schurDet
  rw [Int.neg_mul_neg]

theorem schurDet_nonneg {ss fs ff : Int} (h : fs * fs <= ss * ff) : 0 <= schurDet ss fs ff :=
  Int.sub_nonneg_of_le h

theorem mahalanobis2_diag (ss ff dps dpf : Int) :
    mahalanobis2Num ss 0 ff dps dpf = ff * (dps * dps) + ss * (dpf * dpf) := by
  unfold mahalanobis2Num
  rw [Int.zero_mul (dps * dpf), Int.mul_zero 2, Int.sub_zero]

theorem mahalanobis2_zero_vec (ss fs ff : Int) : mahalanobis2Num ss fs ff 0 0 = 0 := by
  unfold mahalanobis2Num
  rw [Int.mul_zero 0, Int.mul_zero ff, Int.mul_zero fs, Int.mul_zero 2, Int.sub_self, Int.zero_add, Int.mul_zero ss]

theorem mahalanobis2_even_vec (ss fs ff dps dpf : Int) :
    mahalanobis2Num ss fs ff (-dps) (-dpf) = mahalanobis2Num ss fs ff dps dpf := by
  unfold mahalanobis2Num
  rw [Int.neg_mul_neg dps dps, Int.neg_mul_neg dpf dpf, Int.neg_mul_neg dps dpf]

theorem mahalanobis2_scale_vec (k ss fs ff dps dpf : Int) :
    mahalanobis2Num ss fs ff (k * dps) (k * dpf) = k * k * mahalanobis2Num ss fs ff dps dpf := by
  unfold mahalanobis2Num
  have h1 : k * dps * (k * dps) = k * k * (dps * dps) := by
    rw [Int.mul_assoc k dps (k * dps), Int.mul_comm dps (k * dps), Int.mul_assoc k dps dps, <- Int.mul_assoc k k (dps * dps)]
  have h2 : k * dpf * (k * dpf) = k * k * (dpf * dpf) := by
    rw [Int.mul_assoc k dpf (k * dpf), Int.mul_comm dpf (k * dpf), Int.mul_assoc k dpf dpf, <- Int.mul_assoc k k (dpf * dpf)]
  have hc : k * dps * (k * dpf) = k * k * (dps * dpf) := by
    rw [Int.mul_assoc k dps (k * dpf), <- Int.mul_assoc dps k dpf, Int.mul_comm dps k, Int.mul_assoc k dps dpf, <- Int.mul_assoc k k (dps * dpf)]
  rw [h1, h2, hc]
  rw [<- Int.mul_assoc ff (k * k) (dps * dps), Int.mul_comm ff (k * k), Int.mul_assoc (k * k) ff (dps * dps)]
  rw [<- Int.mul_assoc fs (k * k) (dps * dpf), Int.mul_comm fs (k * k), Int.mul_assoc (k * k) fs (dps * dpf)]
  rw [<- Int.mul_assoc 2 (k * k) (fs * (dps * dpf)), Int.mul_comm 2 (k * k), Int.mul_assoc (k * k) 2 (fs * (dps * dpf))]
  rw [<- Int.mul_assoc ss (k * k) (dpf * dpf), Int.mul_comm ss (k * k), Int.mul_assoc (k * k) ss (dpf * dpf)]
  rw [<- Int.mul_sub (k * k) (ff * (dps * dps)) (2 * (fs * (dps * dpf))), <- Int.mul_add (k * k)]

theorem mahalanobis2_eq_schur_split (ss fs ff dps dpf : Int) :
    dps * dps * schurDet ss fs ff + condMeanNum ss fs dps dpf * condMeanNum ss fs dps dpf =
      ss * mahalanobis2Num ss fs ff dps dpf := by
  unfold schurDet condMeanNum mahalanobis2Num
  rw [Int.mul_sub (dps * dps) (ss * ff) (fs * fs)]
  rw [Int.sub_mul (ss * dpf) (fs * dps) (ss * dpf - fs * dps)]
  rw [Int.mul_sub (ss * dpf) (ss * dpf) (fs * dps), Int.mul_sub (fs * dps) (ss * dpf) (fs * dps)]
  rw [Int.mul_add ss (ff * (dps * dps) - 2 * (fs * (dps * dpf))) (ss * (dpf * dpf))]
  -- Prove exact polynomial equality cleanly by rewriting products to canonical (ss*ss*dpf^2, ss*ff*dps^2, fs^2*dps^2, 2*ss*fs*dps*dpf):
  have ha : dps * dps * (ss * ff) = ss * (ff * (dps * dps)) := by
    rw [Int.mul_comm (dps * dps) (ss * ff), Int.mul_assoc ss ff (dps * dps)]
  have hb : dps * dps * (fs * fs) = fs * dps * (fs * dps) := by
    rw [Int.mul_assoc fs dps (fs * dps), Int.mul_comm dps (fs * dps), Int.mul_assoc fs dps dps]
    rw [<- Int.mul_assoc fs fs (dps * dps), Int.mul_comm (fs * fs) (dps * dps)]
  have hc1 : ss * dpf * (ss * dpf) = ss * (ss * (dpf * dpf)) := by
    rw [Int.mul_assoc ss dpf (ss * dpf), Int.mul_comm dpf (ss * dpf), Int.mul_assoc ss dpf dpf]
  have hc2 : ss * dpf * (fs * dps) = ss * (fs * (dps * dpf)) := by
    rw [Int.mul_assoc ss dpf (fs * dps), <- Int.mul_assoc dpf fs dps, Int.mul_comm dpf fs]
    rw [Int.mul_assoc fs dpf dps, Int.mul_comm dpf dps]
  have hc3 : fs * dps * (ss * dpf) = ss * (fs * (dps * dpf)) := by
    rw [Int.mul_comm (fs * dps) (ss * dpf)]
    exact hc2
  rw [ha, hb, hc1, hc2, hc3]
  -- Cancel +(fs*dps)^2 and -(fs*dps)^2 and fold 2*(ss*fs*dps*dpf):
  rw [Int.mul_sub ss (ff * (dps * dps)) (2 * (fs * (dps * dpf)))]
  rw [<- Int.mul_assoc ss 2 (fs * (dps * dpf)), Int.mul_comm ss 2, Int.mul_assoc 2 ss (fs * (dps * dpf))]
  rw [Int.two_mul (ss * (fs * (dps * dpf)))]
  rw [@Int.sub_eq_add_neg (ss * (ff * (dps * dps))) (fs * dps * (fs * dps))]
  rw [@Int.sub_eq_add_neg (ss * (ss * (dpf * dpf))) (ss * (fs * (dps * dpf)))]
  rw [@Int.sub_eq_add_neg (ss * (fs * (dps * dpf))) (fs * dps * (fs * dps))]
  rw [@Int.sub_eq_add_neg (ss * (ss * (dpf * dpf)) + -(ss * (fs * (dps * dpf)))) (ss * (fs * (dps * dpf)) + -(fs * dps * (fs * dps)))]
  rw [@Int.neg_add (ss * (fs * (dps * dpf))) (-(fs * dps * (fs * dps))), Int.neg_neg]
  rw [Int.add_comm (-(ss * (fs * (dps * dpf)))) (fs * dps * (fs * dps))]
  rw [Int.add_assoc (ss * (ff * (dps * dps))) (-(fs * dps * (fs * dps))) ((ss * (ss * (dpf * dpf)) + -(ss * (fs * (dps * dpf)))) + (fs * dps * (fs * dps) + -(ss * (fs * (dps * dpf)))))]
  -- Rearrange (-(fs*dps)^2 + ((ss^2*dpf^2 - K) + ((fs*dps)^2 - K))) -> (ss^2*dpf^2 - (K + K)):
  have hclean : -(fs * dps * (fs * dps)) + ((ss * (ss * (dpf * dpf)) + -(ss * (fs * (dps * dpf)))) + (fs * dps * (fs * dps) + -(ss * (fs * (dps * dpf))))) =
      -(ss * (fs * (dps * dpf)) + ss * (fs * (dps * dpf))) + ss * (ss * (dpf * dpf)) := by
    rw [Int.add_comm (fs * dps * (fs * dps)) (-(ss * (fs * (dps * dpf))))]
    rw [<- Int.add_assoc (ss * (ss * (dpf * dpf)) + -(ss * (fs * (dps * dpf)))) (-(ss * (fs * (dps * dpf)))) (fs * dps * (fs * dps))]
    rw [Int.add_comm ((ss * (ss * (dpf * dpf)) + -(ss * (fs * (dps * dpf)))) + -(ss * (fs * (dps * dpf)))) (fs * dps * (fs * dps))]
    rw [<- Int.add_assoc (-(fs * dps * (fs * dps))) (fs * dps * (fs * dps)) ((ss * (ss * (dpf * dpf)) + -(ss * (fs * (dps * dpf)))) + -(ss * (fs * (dps * dpf))))]
    rw [Int.add_left_neg, Int.zero_add]
    rw [Int.add_assoc (ss * (ss * (dpf * dpf))) (-(ss * (fs * (dps * dpf)))) (-(ss * (fs * (dps * dpf))))]
    rw [<- @Int.neg_add (ss * (fs * (dps * dpf))) (ss * (fs * (dps * dpf)))]
    rw [Int.add_comm (ss * (ss * (dpf * dpf))) (-(ss * (fs * (dps * dpf)) + ss * (fs * (dps * dpf))))]
  rw [hclean, <- Int.add_assoc (ss * (ff * (dps * dps))) (-(ss * (fs * (dps * dpf)) + ss * (fs * (dps * dpf)))) (ss * (ss * (dpf * dpf)))]
  rw [<- @Int.sub_eq_add_neg (ss * (ff * (dps * dps))) (ss * (fs * (dps * dpf)) + ss * (fs * (dps * dpf)))]

theorem mahalanobis2_nonneg {ss fs ff dps dpf : Int}
    (hss : 0 < ss) (hdet : 0 <= schurDet ss fs ff) :
    0 <= mahalanobis2Num ss fs ff dps dpf := by
  have hprod : 0 <= ss * mahalanobis2Num ss fs ff dps dpf := by
    rw [<- mahalanobis2_eq_schur_split]
    exact Int.add_nonneg (Int.mul_nonneg (dl_sq_nonneg dps) hdet) (dl_sq_nonneg (condMeanNum ss fs dps dpf))
  match Int.decLe 0 (mahalanobis2Num ss fs ff dps dpf) with
  | isTrue hge => exact hge
  | isFalse hnm =>
    have hm_neg : mahalanobis2Num ss fs ff dps dpf + 1 <= 0 := Int.lt_of_not_ge hnm
    have hneg1 := Int.add_le_add_left hm_neg (-mahalanobis2Num ss fs ff dps dpf)
    rw [<- Int.add_assoc (-mahalanobis2Num ss fs ff dps dpf) (mahalanobis2Num ss fs ff dps dpf) 1] at hneg1
    rw [Int.add_left_neg, Int.zero_add, Int.add_zero] at hneg1
    have hneg_pos : 0 < -mahalanobis2Num ss fs ff dps dpf :=
      Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hneg1
    have hmul_pos : 0 < ss * (-mahalanobis2Num ss fs ff dps dpf) := Int.mul_pos hss hneg_pos
    rw [Int.mul_neg ss (mahalanobis2Num ss fs ff dps dpf)] at hmul_pos
    have hss_neg := Int.neg_lt_neg hmul_pos
    rw [Int.neg_zero, Int.neg_neg] at hss_neg
    exact absurd (Int.lt_of_le_of_lt hprod hss_neg) (Int.lt_irrefl 0)

theorem mahalanobis2_ge_marginal {ss fs ff dps dpf : Int} (_hss : 0 <= ss) (_hdet : 0 <= schurDet ss fs ff) :
    dps * dps * schurDet ss fs ff <= ss * mahalanobis2Num ss fs ff dps dpf := by
  rw [<- mahalanobis2_eq_schur_split]
  have h1 := Int.add_le_add_left (dl_sq_nonneg (condMeanNum ss fs dps dpf)) (dps * dps * schurDet ss fs ff)
  rw [Int.add_zero] at h1
  exact h1

theorem condMeanNum_eq_zero_stationary (ss fs ff dps dpf : Int) (hc : condMeanNum ss fs dps dpf = 0) :
    dps * dps * schurDet ss fs ff = ss * mahalanobis2Num ss fs ff dps dpf := by
  rw [<- mahalanobis2_eq_schur_split, hc, Int.mul_zero, Int.add_zero]

theorem condMeanNum_diag (ss dps dpf : Int) : condMeanNum ss 0 dps dpf = ss * dpf := by
  unfold condMeanNum
  rw [Int.zero_mul, Int.sub_zero]

theorem condMeanNum_odd (ss fs dps dpf : Int) :
    condMeanNum ss fs (-dps) (-dpf) = -(condMeanNum ss fs dps dpf) := by
  unfold condMeanNum
  rw [Int.mul_neg ss dpf, Int.mul_neg fs dps, @Int.sub_eq_add_neg (-(ss * dpf)) (-(fs * dps))]
  rw [<- @Int.neg_add (ss * dpf) (-(fs * dps)), <- @Int.sub_eq_add_neg (ss * dpf) (fs * dps)]

theorem condMeanNum_scale_vec (k ss fs dps dpf : Int) :
    condMeanNum ss fs (k * dps) (k * dpf) = k * condMeanNum ss fs dps dpf := by
  unfold condMeanNum
  rw [<- Int.mul_assoc ss k dpf, Int.mul_comm ss k, Int.mul_assoc k ss dpf]
  rw [<- Int.mul_assoc fs k dps, Int.mul_comm fs k, Int.mul_assoc k fs dps]
  rw [<- Int.mul_sub k (ss * dpf) (fs * dps)]

theorem schurDet_sample : schurDet 4 2 5 = 16 := rfl

theorem condMeanNum_sample : condMeanNum 4 2 6 3 = 0 := rfl

theorem mahalanobis2_sample : mahalanobis2Num 4 2 5 6 3 = 144 := rfl

theorem mahalanobis2_split_sample : 6 * 6 * schurDet 4 2 5 + 0 * 0 = 4 * mahalanobis2Num 4 2 5 6 3 := rfl

end DuelMahalanobisSchurGain
