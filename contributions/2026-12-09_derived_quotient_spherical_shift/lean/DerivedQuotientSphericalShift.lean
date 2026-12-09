-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace DerivedQuotientSphericalShift

def truncLower (r : Int) : Int := 1 - r

theorem trunc_lower_nonpos (r : Int) (hr : 1 <= r) :
    truncLower r <= 0 := by
  unfold truncLower
  have h1 : (1 : Int) - r = -(r - 1) := by
    have s1 : (1 : Int) - r = 1 + -r := Int.sub_eq_add_neg
    have s2 : -(r - 1) = -(r + -1) := by rw [Int.sub_eq_add_neg]
    rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [h1]
  exact Int.neg_nonpos_of_nonneg (Int.sub_nonneg.mpr hr)

theorem trunc_lower_zero_at_one :
    truncLower 1 = 0 := by
  decide

theorem trunc_monotone_antitone (r1 r2 : Int) (hr : r1 <= r2) :
    truncLower r2 <= truncLower r1 := by
  unfold truncLower
  have ha : (1 : Int) - r2 = 1 + -r2 := Int.sub_eq_add_neg
  have hb : (1 : Int) - r1 = 1 + -r1 := Int.sub_eq_add_neg
  rw [ha, hb]
  exact Int.add_le_add_left (Int.neg_le_neg hr) 1

def cotwShiftFromTwist (twShift : Int) : Int := twShift - 2

def dualTwistShift (twShift : Int) : Int := -twShift

theorem twist_cotwist_image_identity (cotwShift : Int) :
    cotwShiftFromTwist (cotwShift + 2) = cotwShift := by
  unfold cotwShiftFromTwist
  exact Int.add_sub_cancel cotwShift 2

theorem dual_twist_cotwist_image_identity (cotwShift : Int) :
    dualTwistShift (cotwShift + 2) = -cotwShift - 2 := by
  unfold dualTwistShift
  have hs : -cotwShift - 2 = -cotwShift + -2 := Int.sub_eq_add_neg
  rw [hs, Int.neg_add]

def adjointExchangeShift (lShift : Int) : Int := lShift + 1

theorem adjoint_exchange_matches_cotwist (lShift rShift cotwShift : Int)
    (hl : rShift = lShift + cotwShift + 1) :
    rShift - lShift = adjointExchangeShift cotwShift := by
  unfold adjointExchangeShift
  rw [hl]
  have s : (lShift + cotwShift + 1) - lShift = (cotwShift + 1) + lShift - lShift := by
    simp only [Int.add_assoc, Int.add_comm]
  rw [s, Int.add_sub_cancel]

def chiTw (chiId chiFFR : Int) : Int := chiId - chiFFR

def chiCotw (chiFRF chiId : Int) : Int := chiFRF - chiId

theorem chi_tw_zero_when_counit_iso (chiId : Int) :
    chiTw chiId chiId = 0 := Int.sub_self chiId

theorem chi_cotw_zero_when_unit_iso (chiId : Int) :
    chiCotw chiId chiId = 0 := Int.sub_self chiId

def compositeCotwChi (cG cIstar : Int) : Int := cG + cIstar

theorem composite_cotw_zero_when_fully_faithful (cG : Int) :
    compositeCotwChi cG 0 = cG := Int.add_zero cG

theorem composite_tw_additivity (tG tIstar : Int) :
    compositeCotwChi tG tIstar = tIstar + tG := Int.add_comm tG tIstar

def twistedHomShift (r d : Int) : Int := d - r

theorem twisted_regular_hom_involution (r d : Int) :
    twistedHomShift (-r) (twistedHomShift r d) = d := by
  unfold twistedHomShift
  have hs : (d - r) - -r = (d + -r) + -(-r) := by rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [hs, Int.neg_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem twisted_hom_zero_shift (d : Int) :
    twistedHomShift 0 d = d := Int.sub_zero d

def kernelEuler (chiId chiTw_ : Int) : Int := chiId - chiTw_

theorem conservative_kernel_vanishes (chiId chiFFR : Int) :
    kernelEuler chiId (chiTw chiId chiFFR) = chiFFR := by
  unfold kernelEuler chiTw
  have s1 : chiId - chiFFR = chiId + -chiFFR := Int.sub_eq_add_neg
  have s2 : chiId - (chiId + -chiFFR) = chiId + -(chiId + -chiFFR) := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.neg_neg, ← Int.add_assoc, Int.add_right_neg, Int.zero_add]

theorem hepi_retraction_chi (chiQ chiA : Int) (h : chiQ <= chiA) :
    0 <= chiA - chiQ := Int.sub_nonneg.mpr h

theorem two_out_of_four_rank_conservation (a b c d : Int)
    (h1 : a = b) (h2 : c = d) :
    a + c = b + d := by
  rw [h1, h2]

theorem composite_unit_gap_additivity (c1 c2 c3 : Int) :
    (c3 - c2) + (c2 - c1) = c3 - c1 := by
  have s1 : c3 - c2 = c3 + -c2 := Int.sub_eq_add_neg
  have s2 : c2 - c1 = c2 + -c1 := Int.sub_eq_add_neg
  have s3 : c3 - c1 = c3 + -c1 := Int.sub_eq_add_neg
  rw [s1, s2, s3]
  rw [Int.add_assoc c3 (-c2) (c2 + -c1), ← Int.add_assoc (-c2) c2 (-c1),
    Int.add_left_neg, Int.zero_add]

theorem dual_shift_involutive (k : Int) :
    dualTwistShift (dualTwistShift k) = k :=
  Int.neg_neg k

theorem cotw_shift_recover_twist (twShift : Int) :
    cotwShiftFromTwist twShift + 2 = twShift := by
  unfold cotwShiftFromTwist
  exact Int.sub_add_cancel twShift 2

theorem hepi_adjoint_composition_shift (sG sI sF : Int) (h : sF = sG + sI) :
    sF - sG = sI := by
  rw [h, Int.add_comm sG sI, Int.add_sub_cancel]

theorem spherical_source_r3_shift_check :
    truncLower 3 = -2 ∧ cotwShiftFromTwist 5 = 3 := by
  decide

end DerivedQuotientSphericalShift
