/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11302
  Liu & Zhang — Propagator Backflow Hubbard Remainder Decomposition
  (20 theorems, Init-only).
-/

namespace PropagatorBackflowHubbardRemainder

def hubSite (nyu nyd : Int) : Int := nyu * nyd

def hartreeSite (nyu nyd nxu nxd : Int) : Int := nxd * nyu + nxu * nyd - nxu * nxd

def remOmega (nyu nyd nxu nxd : Int) : Int := (nyu - nxu) * (nyd - nxd)

theorem hubbard_hartree_decomp (nyu nyd nxu nxd : Int) :
    hubSite nyu nyd - hartreeSite nyu nyd nxu nxd = remOmega nyu nyd nxu nxd := by
  unfold hubSite hartreeSite remOmega
  rw [Int.sub_mul nyu nxu (nyd - nxd), Int.mul_sub nyu nyd nxd, Int.mul_sub nxu nyd nxd]
  rw [Int.mul_comm nxd nyu]
  rw [@Int.sub_eq_add_neg (nyu * nyd) (nyu * nxd + nxu * nyd - nxu * nxd)]
  rw [@Int.sub_eq_add_neg (nyu * nxd + nxu * nyd) (nxu * nxd), @Int.neg_add (nyu * nxd + nxu * nyd) (-(nxu * nxd))]
  rw [Int.neg_neg, @Int.neg_add (nyu * nxd) (nxu * nyd)]
  rw [@Int.sub_eq_add_neg (nyu * nyd - nyu * nxd) (nxu * nyd - nxu * nxd), @Int.neg_sub (nxu * nyd) (nxu * nxd)]
  rw [@Int.sub_eq_add_neg (nyu * nyd) (nyu * nxd), @Int.sub_eq_add_neg (nxu * nxd) (nxu * nyd)]
  rw [Int.add_assoc (-(nyu * nxd)) (-(nxu * nyd)) (nxu * nxd), Int.add_comm (-(nxu * nyd)) (nxu * nxd)]
  rw [<- Int.add_assoc (nyu * nyd) (-(nyu * nxd)) (nxu * nxd + -(nxu * nyd))]

theorem remOmega_diag (nu nd : Int) : remOmega nu nd nu nd = 0 := by
  unfold remOmega
  rw [Int.sub_self, Int.zero_mul]

theorem remOmega_same_up (nu nyd nxd : Int) : remOmega nu nyd nu nxd = 0 := by
  unfold remOmega
  rw [Int.sub_self, Int.zero_mul]

theorem remOmega_same_down (nyu nd nxu : Int) : remOmega nyu nd nxu nd = 0 := by
  unfold remOmega
  rw [Int.sub_self, Int.mul_zero]

theorem remOmega_symm (nyu nyd nxu nxd : Int) :
    remOmega nyu nyd nxu nxd = remOmega nxu nxd nyu nyd := by
  unfold remOmega
  rw [<- Int.neg_sub nxu nyu, <- Int.neg_sub nxd nyd, Int.neg_mul_neg]

theorem remOmega_flip_y_up (nyu nyd nxu nxd : Int) :
    remOmega nxu nyd nyu nxd = -(remOmega nyu nyd nxu nxd) := by
  unfold remOmega
  rw [<- Int.neg_sub nyu nxu, Int.neg_mul]

theorem remOmega_flip_y_down (nyu nyd nxu nxd : Int) :
    remOmega nyu nxd nxu nyd = -(remOmega nyu nyd nxu nxd) := by
  unfold remOmega
  rw [<- Int.neg_sub nyd nxd, Int.mul_neg]

theorem remOmega_nonneg_same_sign {nyu nyd nxu nxd : Int} (hu : nxu <= nyu) (hd : nxd <= nyd) :
    0 <= remOmega nyu nyd nxu nxd :=
  Int.mul_nonneg (Int.sub_nonneg_of_le hu) (Int.sub_nonneg_of_le hd)

theorem remOmega_nonpos_opp_sign {nyu nyd nxu nxd : Int} (hu : nyu <= nxu) (hd : nxd <= nyd) :
    remOmega nyu nyd nxu nxd <= 0 :=
  Int.mul_nonpos_of_nonpos_of_nonneg (Int.sub_nonpos_of_le hu) (Int.sub_nonneg_of_le hd)

theorem remOmega_le_one {nyu nyd nxu nxd : Int}
    (huy : 0 <= nyu) (hu1 : nyu <= 1) (hux : 0 <= nxu) (hx1 : nxu <= 1)
    (hdy : 0 <= nyd) (hd1 : nyd <= 1) (hdx : 0 <= nxd) (hdx1 : nxd <= 1) :
    remOmega nyu nyd nxu nxd <= 1 := by
  unfold remOmega
  have ha : nyu - nxu <= 1 := by
    have h := Int.sub_le_sub hu1 hux
    rw [Int.sub_zero] at h
    exact h
  have hna : -1 <= nyu - nxu := by
    have h := Int.sub_le_sub huy hx1
    rw [Int.zero_sub] at h
    exact h
  have hb : nyd - nxd <= 1 := by
    have h := Int.sub_le_sub hd1 hdx
    rw [Int.sub_zero] at h
    exact h
  have hnb : -1 <= nyd - nxd := by
    have h := Int.sub_le_sub hdy hdx1
    rw [Int.zero_sub] at h
    exact h
  cases (inferInstance : Decidable (0 <= nyu - nxu)) with
  | isTrue hpa =>
    cases (inferInstance : Decidable (0 <= nyd - nxd)) with
    | isTrue hpb =>
      have hm := Int.mul_le_mul ha hb hpb (Int.le_of_lt (by decide : (0 : Int) < 1))
      rw [Int.mul_one] at hm
      exact hm
    | isFalse hnpb =>
      exact Int.le_trans (Int.mul_nonpos_of_nonneg_of_nonpos hpa (Int.le_of_lt (Int.lt_of_not_ge hnpb)))
        (Int.le_of_lt (by decide : (0 : Int) < 1))
  | isFalse hnpa =>
    cases (inferInstance : Decidable (0 <= nyd - nxd)) with
    | isTrue hpb =>
      exact Int.le_trans (Int.mul_nonpos_of_nonpos_of_nonneg (Int.le_of_lt (Int.lt_of_not_ge hnpa)) hpb)
        (Int.le_of_lt (by decide : (0 : Int) < 1))
    | isFalse hnpb =>
      rw [<- Int.neg_mul_neg (nyu - nxu) (nyd - nxd)]
      have h1 : -(nyu - nxu) <= 1 := by
        have ht := Int.neg_le_neg hna
        rw [Int.neg_neg] at ht
        exact ht
      have h2 : -(nyd - nxd) <= 1 := by
        have ht := Int.neg_le_neg hnb
        rw [Int.neg_neg] at ht
        exact ht
      have hp1 : 0 <= -(nyu - nxu) := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hnpa))
      have hp2 : 0 <= -(nyd - nxd) := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hnpb))
      have hm := Int.mul_le_mul h1 h2 hp2 (Int.le_of_lt (by decide : (0 : Int) < 1))
      rw [Int.mul_one] at hm
      exact hm

theorem hartreeSite_match_full (nu nd : Int) : hartreeSite nu nd nu nd = hubSite nu nd := by
  unfold hartreeSite hubSite
  rw [Int.mul_comm nd nu, Int.add_sub_cancel]

theorem hartreeSite_zero_ref (nyu nyd : Int) : hartreeSite nyu nyd 0 0 = 0 := by
  unfold hartreeSite
  rw [Int.zero_mul, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.sub_zero]

theorem hubSite_nonneg {nyu nyd : Int} (hu : 0 <= nyu) (hd : 0 <= nyd) : 0 <= hubSite nyu nyd :=
  Int.mul_nonneg hu hd

theorem hubSite_comm (a b : Int) : hubSite a b = hubSite b a := Int.mul_comm a b

theorem hubSite_doubly_occ : hubSite 1 1 = 1 := rfl

theorem hubSite_empty : hubSite 0 0 = 0 := rfl

theorem remOmega_sample_pos1 : remOmega 1 1 0 0 = 1 := rfl

theorem remOmega_sample_neg1 : remOmega 1 0 0 1 = -1 := rfl

theorem remOmega_sample_zero : remOmega 1 1 1 0 = 0 := rfl

theorem hartreeSite_sample : hartreeSite 1 1 0 0 = 0 := rfl

end PropagatorBackflowHubbardRemainder
