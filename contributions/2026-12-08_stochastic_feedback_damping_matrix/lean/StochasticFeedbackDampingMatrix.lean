/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11208
  Moueddene, Perez & Dzubiella — Stochastic Feedback Damping Discriminant
  (20 theorems, Init-only).
-/

namespace StochasticFeedbackDampingMatrix

def fbTrace (ax aphi : Int) : Int := ax + aphi

def fbDet (ax aphi coup : Int) : Int := ax * aphi - coup

def fbDisc (ax aphi coup : Int) : Int :=
  fbTrace ax aphi * fbTrace ax aphi - 4 * fbDet ax aphi coup

theorem fb_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem fbDisc_exact (ax aphi coup : Int) :
    fbDisc ax aphi coup = (ax - aphi) * (ax - aphi) + 4 * coup := by
  unfold fbDisc fbTrace fbDet
  have hsum : (ax - aphi) * (ax - aphi) + 4 * (ax * aphi) = (ax + aphi) * (ax + aphi) := by
    rw [@Int.sub_eq_add_neg ax aphi, Int.add_mul ax (-aphi) (ax + -aphi)]
    rw [Int.mul_add ax ax (-aphi), Int.mul_add (-aphi) ax (-aphi)]
    rw [Int.mul_neg ax aphi, Int.neg_mul aphi ax, Int.neg_mul_neg aphi aphi, Int.mul_comm aphi ax]
    rw [Int.add_mul ax aphi (ax + aphi), Int.mul_add ax ax aphi, Int.mul_add aphi ax aphi, Int.mul_comm aphi ax]
    have h4 : 4 * (ax * aphi) = (ax * aphi + ax * aphi) + (ax * aphi + ax * aphi) := by
      rw [show (4 : Int) = (1 + 1) + (1 + 1) from rfl, Int.add_mul (1 + 1) (1 + 1) (ax * aphi)]
      rw [Int.add_mul 1 1 (ax * aphi), Int.one_mul]
    rw [h4]
    rw [Int.add_assoc (ax * ax + -(ax * aphi)) (-(ax * aphi) + aphi * aphi) ((ax * aphi + ax * aphi) + (ax * aphi + ax * aphi))]
    rw [Int.add_comm (-(ax * aphi) + aphi * aphi) ((ax * aphi + ax * aphi) + (ax * aphi + ax * aphi))]
    rw [<- Int.add_assoc ((ax * aphi + ax * aphi) + (ax * aphi + ax * aphi)) (-(ax * aphi)) (aphi * aphi)]
    rw [Int.add_assoc (ax * aphi + ax * aphi) (ax * aphi + ax * aphi) (-(ax * aphi))]
    rw [Int.add_assoc (ax * aphi) (ax * aphi) (-(ax * aphi)), Int.add_right_neg, Int.add_zero]
    rw [Int.add_comm (ax * aphi + ax * aphi) (ax * aphi)]
    rw [Int.add_assoc (ax * aphi) (ax * aphi + ax * aphi) (aphi * aphi)]
    rw [Int.add_assoc (ax * ax) (-(ax * aphi)) (ax * aphi + ((ax * aphi + ax * aphi) + aphi * aphi))]
    rw [<- Int.add_assoc (-(ax * aphi)) (ax * aphi) ((ax * aphi + ax * aphi) + aphi * aphi)]
    rw [Int.add_left_neg, Int.zero_add, Int.add_assoc (ax * aphi) (ax * aphi) (aphi * aphi)]
    rw [<- Int.add_assoc (ax * ax) (ax * aphi) (ax * aphi + aphi * aphi)]
  rw [<- hsum, Int.mul_sub 4 (ax * aphi) coup]
  rw [@Int.sub_eq_add_neg ((ax - aphi) * (ax - aphi) + 4 * (ax * aphi)) (4 * (ax * aphi) - 4 * coup)]
  rw [@Int.neg_sub (4 * (ax * aphi)) (4 * coup), @Int.sub_eq_add_neg (4 * coup) (4 * (ax * aphi))]
  rw [Int.add_assoc ((ax - aphi) * (ax - aphi)) (4 * (ax * aphi)) (4 * coup + -(4 * (ax * aphi)))]
  rw [Int.add_comm (4 * coup) (-(4 * (ax * aphi)))]
  rw [<- Int.add_assoc (4 * (ax * aphi)) (-(4 * (ax * aphi))) (4 * coup), Int.add_right_neg, Int.zero_add]

theorem fbDisc_real_eigs {coup : Int} (hc : 0 <= coup) (ax aphi : Int) :
    0 <= fbDisc ax aphi coup := by
  rw [fbDisc_exact]
  exact Int.add_nonneg (fb_sq_nonneg (ax - aphi))
    (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 4)) hc)

theorem fbDisc_zero_coupling (ax aphi : Int) :
    fbDisc ax aphi 0 = (ax - aphi) * (ax - aphi) := by
  rw [fbDisc_exact, Int.mul_zero, Int.add_zero]

theorem fbDisc_degenerate (a : Int) : fbDisc a a 0 = 0 := by
  rw [fbDisc_zero_coupling, Int.sub_self, Int.mul_zero]

theorem fbDisc_symm_rates (ax aphi coup : Int) :
    fbDisc ax aphi coup = fbDisc aphi ax coup := by
  rw [fbDisc_exact ax aphi coup, fbDisc_exact aphi ax coup]
  rw [<- Int.neg_sub ax aphi, Int.neg_mul_neg]

theorem fbDisc_shift_rates (ax aphi c coup : Int) :
    fbDisc (ax + c) (aphi + c) coup = fbDisc ax aphi coup := by
  rw [fbDisc_exact, fbDisc_exact, Int.add_sub_add_right]

theorem fbDisc_mono_coup {ax aphi c1 c2 : Int} (h : c1 <= c2) :
    fbDisc ax aphi c1 <= fbDisc ax aphi c2 := by
  rw [fbDisc_exact, fbDisc_exact]
  exact Int.add_le_add_left
    (Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt (by decide : (0 : Int) < 4)))
    ((ax - aphi) * (ax - aphi))

theorem fbDet_pos {ax aphi coup : Int} (h : coup + 1 <= ax * aphi) : 1 <= fbDet ax aphi coup := by
  unfold fbDet
  have hs := Int.sub_le_sub_right h coup
  rw [Int.add_comm coup 1, Int.add_sub_cancel] at hs
  exact hs

theorem fbDet_nonneg {ax aphi coup : Int} (h : coup <= ax * aphi) : 0 <= fbDet ax aphi coup :=
  Int.sub_nonneg_of_le h

theorem fbDet_uncoupled (ax aphi : Int) : fbDet ax aphi 0 = ax * aphi :=
  Int.sub_zero (ax * aphi)

theorem fbDet_anti_coup {ax aphi c1 c2 : Int} (h : c1 <= c2) :
    fbDet ax aphi c2 <= fbDet ax aphi c1 :=
  Int.sub_le_sub_left h (ax * aphi)

theorem fbDet_symm (ax aphi coup : Int) : fbDet ax aphi coup = fbDet aphi ax coup := by
  unfold fbDet
  rw [Int.mul_comm ax aphi]

theorem fbTrace_pos {ax aphi : Int} (h1 : 0 < ax) (h2 : 0 < aphi) : 0 < fbTrace ax aphi :=
  Int.add_pos h1 h2

theorem fbTrace_comm (ax aphi : Int) : fbTrace ax aphi = fbTrace aphi ax :=
  Int.add_comm ax aphi

theorem fbTrace_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    fbTrace a1 b1 <= fbTrace a2 b2 :=
  Int.add_le_add ha hb

theorem fbDisc_ge_coup (ax aphi coup : Int) : 4 * coup <= fbDisc ax aphi coup := by
  rw [fbDisc_exact]
  exact Int.le_add_of_nonneg_left (fb_sq_nonneg (ax - aphi))

theorem fbTrace_sample : fbTrace 3 2 = 5 := rfl

theorem fbDet_sample : fbDet 3 2 1 = 5 := rfl

theorem fbDisc_sample : fbDisc 3 2 1 = 5 := rfl

end StochasticFeedbackDampingMatrix
