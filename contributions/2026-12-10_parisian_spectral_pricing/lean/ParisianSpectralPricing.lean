-- Constructive Init-only formalization for arXiv:2612.09863 (Parisian Spectral Pricing)

namespace ParisianSpectralPricing

theorem run_le_cum_implies_threshold (run cum ell : Nat)
    (hrc : run <= cum) (hc : cum < ell) : run < ell :=
  Nat.lt_of_le_of_lt hrc hc

theorem run_step_below (cum cur : Nat) (h : cur <= cum) :
    cur + 1 <= cum + 1 :=
  Nat.add_le_add_right h 1

def boolInd (b : Bool) : Nat :=
  match b with
  | true => 1
  | false => 0

theorem cum_ind_le_con_ind (bCum bCon : Bool) (h : bCum = true → bCon = true) :
    boolInd bCum <= boolInd bCon := by
  cases bCum with
  | false => exact Nat.zero_le _
  | true =>
    rw [h rfl]
    exact Nat.le_refl 1

theorem con_ind_le_vanilla_ind (bAlive bCon : Bool) :
    boolInd (bAlive && bCon) <= boolInd bAlive := by
  cases bAlive <;> cases bCon <;> decide

theorem weighted_payoff_mono (w g a b : Int) (hw : 0 <= w) (hg : 0 <= g) (hab : a <= b) :
    w * g * a <= w * g * b :=
  Int.mul_le_mul_of_nonneg_left hab (Int.mul_nonneg hw hg)

theorem price_ordering_three_step (vCum vCon vD : Int)
    (h0 : 0 <= vCum) (h1 : vCum <= vCon) (h2 : vCon <= vD) :
    0 <= vD :=
  Int.le_trans h0 (Int.le_trans h1 h2)

theorem max_le_self_left (a b : Nat) : a <= max a b := Nat.le_max_left a b

theorem max_le_self_right (a b : Nat) : b <= max a b := Nat.le_max_right a b

def det2 (a b c d : Int) : Int := a * d - b * c

theorem det2_id : det2 1 0 0 1 = 1 := by decide

theorem det2_row_shear (a b c d k : Int) :
    det2 (a + k * c) (b + k * d) c d = det2 a b c d := by
  dsimp [det2]
  rw [Int.add_mul, Int.add_mul, Int.sub_eq_add_neg, Int.neg_add]
  have hc : k * c * d = k * d * c := by ac_rfl
  rw [hc, Int.sub_eq_add_neg]
  have hs : a * d + k * d * c + (-(b * c) + -(k * d * c)) =
      (a * d + -(b * c)) + (k * d * c + -(k * d * c)) := by ac_rfl
  rw [hs, Int.add_right_neg, Int.add_zero]

def scaledLayerDet (w c s : Int) : Int := (w * c) * (w * c) - s * (-(w * w) * s)

theorem scaledLayerDet_eq (w c s : Int) :
    scaledLayerDet w c s = (w * w) * (c * c + s * s) := by
  dsimp [scaledLayerDet]
  have h1 : (w * c) * (w * c) = (w * w) * (c * c) := by ac_rfl
  have h2 : s * (-(w * w) * s) = -((w * w) * (s * s)) := by
    rw [Int.neg_mul, Int.mul_neg]
    congr 1
    ac_rfl
  rw [h1, h2, Int.sub_eq_add_neg, Int.neg_neg, Int.mul_add]

theorem scaledLayerDet_unit (w c s : Int) (h : c * c + s * s = 1) :
    scaledLayerDet w c s = w * w := by
  rw [scaledLayerDet_eq, h, Int.mul_one]

theorem det2_symm (a b c d : Int) : det2 a b c d = det2 d b c a := by
  dsimp [det2]
  rw [Int.mul_comm a d]

theorem det2_transpose (a b c d : Int) : det2 a c b d = det2 a b c d := by
  dsimp [det2]
  rw [Int.mul_comm c b]

theorem schur_1d_elimination (aII aIC bCI bCC uI : Int) :
    (aII * bCC - aIC * bCI) * uI =
      aII * (bCC * uI) + aIC * (-(bCI * uI)) := by
  rw [Int.sub_mul, Int.mul_assoc, Int.mul_assoc, Int.mul_neg, Int.sub_eq_add_neg]

theorem schur_matching_residual (bCI bCC uI : Int) :
    bCI * (bCC * uI) + bCC * (-(bCI * uI)) = 0 := by
  rw [← Int.mul_assoc, Int.mul_comm bCI bCC, Int.mul_assoc, Int.mul_neg, Int.add_right_neg]

theorem pythagorean_det_3_4_5 : det2 3 4 (-4) 3 = 25 := by decide

theorem pythagorean_det_5_12_13 : det2 5 12 (-12) 5 = 169 := by decide

theorem occupation_clock_monotone (x y a : Nat) (h : x <= y) : x + a <= y + a :=
  Nat.add_le_add_right h a

theorem parisian_age_reset (t : Int) : t - t = 0 := Int.sub_self t

#print axioms run_le_cum_implies_threshold
#print axioms scaledLayerDet_eq
#print axioms schur_1d_elimination

end ParisianSpectralPricing
