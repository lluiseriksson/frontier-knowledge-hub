/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11443
  Siviglia — Shallow-Water-Exner Path-Conservative Fluctuation Splitting
  (20 theorems, Init-only).
-/

namespace ExnerRiemannPathFluctuation

def fluxMinus2 (dTot absD : Int) : Int := dTot - absD

def fluxPlus2 (dTot absD : Int) : Int := dTot + absD

def charPolyFixed (u c lam : Int) : Int :=
  lam * lam * lam - 2 * u * (lam * lam) + (u * u - c * c) * lam

theorem flux_sum_conserve (dTot absD : Int) :
    fluxMinus2 dTot absD + fluxPlus2 dTot absD = 2 * dTot := by
  unfold fluxMinus2 fluxPlus2
  rw [@Int.sub_eq_add_neg dTot absD, Int.add_assoc dTot (-absD) (dTot + absD)]
  rw [Int.add_comm (-absD) (dTot + absD), Int.add_assoc dTot absD (-absD)]
  rw [Int.add_right_neg, Int.add_zero, <- Int.two_mul dTot]

theorem flux_diff_dissip (dTot absD : Int) :
    fluxPlus2 dTot absD - fluxMinus2 dTot absD = 2 * absD := by
  unfold fluxMinus2 fluxPlus2
  rw [@Int.sub_eq_add_neg dTot absD, @Int.sub_eq_add_neg (dTot + absD) (dTot + -absD)]
  rw [@Int.neg_add dTot (-absD), Int.neg_neg]
  rw [Int.add_assoc dTot absD (-dTot + absD), Int.add_comm absD (-dTot + absD)]
  rw [Int.add_assoc (-dTot) absD absD, <- Int.add_assoc dTot (-dTot) (absD + absD)]
  rw [Int.add_right_neg, Int.zero_add, <- Int.two_mul absD]

theorem fluxMinus2_le_fluxPlus2 {dTot absD : Int} (h : 0 <= absD) :
    fluxMinus2 dTot absD <= fluxPlus2 dTot absD := by
  unfold fluxMinus2 fluxPlus2
  have ha : -absD <= absD := Int.le_trans (Int.neg_nonpos_of_nonneg h) h
  rw [@Int.sub_eq_add_neg dTot absD]
  exact Int.add_le_add_left ha dTot

theorem flux_zero_dissip (dTot : Int) :
    fluxMinus2 dTot 0 = dTot /\ fluxPlus2 dTot 0 = dTot :=
  ⟨Int.sub_zero dTot, Int.add_zero dTot⟩

theorem fluxMinus2_mono_d {d1 d2 absD : Int} (h : d1 <= d2) :
    fluxMinus2 d1 absD <= fluxMinus2 d2 absD := Int.sub_le_sub_right h absD

theorem fluxPlus2_mono_d {d1 d2 absD : Int} (h : d1 <= d2) :
    fluxPlus2 d1 absD <= fluxPlus2 d2 absD := Int.add_le_add_right h absD

theorem fluxMinus2_anti_visc {dTot a1 a2 : Int} (h : a1 <= a2) :
    fluxMinus2 dTot a2 <= fluxMinus2 dTot a1 := Int.sub_le_sub_left h dTot

theorem fluxPlus2_mono_visc {dTot a1 a2 : Int} (h : a1 <= a2) :
    fluxPlus2 dTot a1 <= fluxPlus2 dTot a2 := Int.add_le_add_left h dTot

theorem charPolyFixed_zero_root (u c : Int) : charPolyFixed u c 0 = 0 := by
  unfold charPolyFixed
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem charPolyFixed_static (c : Int) :
    charPolyFixed 0 c c = 0 := by
  unfold charPolyFixed
  rw [Int.mul_zero, Int.zero_mul, Int.zero_mul, Int.zero_sub, Int.sub_zero]
  rw [Int.neg_mul (c * c) c, Int.add_right_neg]

theorem charPolyFixed_static_neg (c : Int) :
    charPolyFixed 0 c (-c) = 0 := by
  unfold charPolyFixed
  rw [Int.mul_zero, Int.zero_mul, Int.zero_mul, Int.zero_sub, Int.sub_zero]
  rw [Int.neg_mul_neg c c, Int.mul_neg (c * c) c, Int.neg_mul (c * c) (-c), Int.mul_neg (c * c) c, Int.neg_neg]
  exact Int.add_left_neg _

theorem charPolyFixed_factor (u c lam : Int) :
    charPolyFixed u c lam = lam * ((lam - u) * (lam - u) - c * c) := by
  unfold charPolyFixed
  rw [@Int.sub_eq_add_neg lam u, Int.add_mul lam (-u) (lam + -u), @Int.mul_add lam lam (-u), @Int.mul_add (-u) lam (-u)]
  rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul u u, Int.neg_neg, Int.mul_comm u lam]
  rw [Int.add_assoc (lam * lam) (-(lam * u)) (-(lam * u) + u * u), <- Int.add_assoc (-(lam * u)) (-(lam * u)) (u * u)]
  rw [<- @Int.neg_add (lam * u) (lam * u), <- Int.two_mul (lam * u)]
  rw [Int.add_comm (-(2 * (lam * u))) (u * u), <- Int.add_assoc (lam * lam) (u * u) (-(2 * (lam * u)))]
  rw [<- @Int.sub_eq_add_neg (lam * lam + u * u) (2 * (lam * u))]
  rw [Int.mul_sub lam (lam * lam + u * u - 2 * (lam * u)) (c * c)]
  rw [Int.mul_sub lam (lam * lam + u * u) (2 * (lam * u)), @Int.mul_add lam (lam * lam) (u * u)]
  rw [<- Int.mul_assoc lam lam lam, Int.mul_comm lam (2 * (lam * u)), Int.mul_assoc 2 (lam * u) lam]
  rw [Int.mul_comm (lam * u) lam, <- Int.mul_assoc lam lam u, Int.mul_comm (lam * lam) u, <- Int.mul_assoc 2 u (lam * lam)]
  rw [@Int.sub_eq_add_neg (lam * lam * lam + lam * (u * u)) (2 * u * (lam * lam))]
  rw [@Int.sub_eq_add_neg (lam * lam * lam) (2 * u * (lam * lam))]
  rw [Int.add_assoc (lam * lam * lam) (lam * (u * u)) (-(2 * u * (lam * lam))), Int.add_comm (lam * (u * u)) (-(2 * u * (lam * lam)))]
  rw [<- Int.add_assoc (lam * lam * lam) (-(2 * u * (lam * lam))) (lam * (u * u))]
  rw [Int.mul_comm lam (u * u), Int.mul_comm lam (c * c)]
  rw [@Int.sub_eq_add_neg (lam * lam * lam + -(2 * u * (lam * lam)) + u * u * lam) (c * c * lam)]
  rw [@Int.sub_eq_add_neg (u * u) (c * c), Int.add_mul (u * u) (-(c * c)) lam, Int.neg_mul (c * c) lam]
  rw [Int.add_assoc (lam * lam * lam + -(2 * u * (lam * lam))) (u * u * lam) (-(c * c * lam))]

theorem charPolyFixed_pos_wave (u c : Int) :
    charPolyFixed u c (u + c) = 0 := by
  rw [charPolyFixed_factor, Int.add_comm u c, Int.add_sub_cancel, Int.sub_self, Int.mul_zero]

theorem charPolyFixed_neg_wave (u c : Int) :
    charPolyFixed u c (u - c) = 0 := by
  rw [charPolyFixed_factor, @Int.sub_eq_add_neg u c, @Int.sub_eq_add_neg (u + -c) u]
  rw [Int.add_comm u (-c), Int.add_assoc (-c) u (-u), Int.add_right_neg, Int.add_zero]
  rw [Int.neg_mul_neg c c, Int.sub_self, Int.mul_zero]

theorem cflDenom_pos {u c : Int} (hu : 0 <= u) (hc : 0 < c) : 0 < u + c :=
  Int.add_pos_of_nonneg_of_pos hu hc

theorem flux_jump_nonneg {dTot absD : Int} (h : 0 <= absD) :
    0 <= fluxPlus2 dTot absD - fluxMinus2 dTot absD := by
  rw [flux_diff_dissip]
  exact Int.mul_nonneg (by decide) h

theorem fluxMinus2_sample : fluxMinus2 12 4 = 8 := rfl

theorem fluxPlus2_sample : fluxPlus2 12 4 = 16 := rfl

theorem charPolyFixed_sample0 : charPolyFixed 3 2 0 = 0 := rfl

theorem charPolyFixed_sampleWave : charPolyFixed 3 2 5 = 0 := rfl

end ExnerRiemannPathFluctuation
