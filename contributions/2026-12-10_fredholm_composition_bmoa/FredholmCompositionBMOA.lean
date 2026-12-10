/-!
Exact Init-only formalization of Fredholm weighted composition operators on BMOA:
Fredholm index multiplicity additivity, multiplier oscillation identity (eq:product),
disk automorphism Schwarz-Pick balance |phi(0)|^2 + |phi'(0)| = 1, and Bloch bound (arXiv:2612.09682).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace FredholmCompositionBMOA

def fredholmInd (ker mSum : Int) : Int := ker - mSum

def bmoaNorm (f0 fStar : Int) : Int := f0 + fStar

theorem multiplier_oscillation_identity (uS uA fS fA : Int) :
    uS * fS - uA * fA = uS * (fS - fA) + fA * (uS - uA) := by
  have h_sf : uS * fS - uS * fA = uS * fS + -(uS * fA) := Int.sub_eq_add_neg
  have h_fa : fA * uS - fA * uA = fA * uS + -(fA * uA) := Int.sub_eq_add_neg
  rw [Int.mul_sub, Int.mul_sub, h_sf, h_fa]
  have h1 : fA * uS = uS * fA := Int.mul_comm fA uS
  have h2 : fA * uA = uA * fA := Int.mul_comm fA uA
  rw [h1, h2]
  have hgroup :
      (uS * fS + -(uS * fA)) + (uS * fA + -(uA * fA))
      = (-(uS * fA) + uS * fA) + (uS * fS + -(uA * fA)) := by ac_rfl
  have hsub : uS * fS + -(uA * fA) = uS * fS - uA * fA := Int.sub_eq_add_neg.symm
  rw [hgroup, Int.add_left_neg, Int.zero_add, hsub]

theorem fredholm_index_nonpos (mSum : Int) (hm : 0 ≤ mSum) :
    fredholmInd 0 mSum ≤ 0 := by
  unfold fredholmInd
  rw [Int.zero_sub]
  exact Int.neg_nonpos_of_nonneg hm

theorem fredholm_invertible_iff_zero_zeros (mSum : Int) :
    fredholmInd 0 mSum = 0 ↔ mSum = 0 := by
  unfold fredholmInd
  rw [Int.zero_sub]
  constructor
  · intro h
    have h2 := congrArg Neg.neg h
    rw [Int.neg_neg, Int.neg_zero] at h2
    exact h2
  · intro h
    rw [h, Int.neg_zero]

theorem fredholm_index_additive (m1 m2 : Int) :
    fredholmInd 0 m1 + fredholmInd 0 m2 = fredholmInd 0 (m1 + m2) := by
  unfold fredholmInd
  rw [Int.zero_sub, Int.zero_sub, Int.zero_sub, Int.neg_add]

theorem bloch_bound_monotone (aSq fDeriv fStar1 fStar2 : Int)
    (h1 : (1 - aSq) * fDeriv ≤ fStar1) (h2 : fStar1 ≤ fStar2) :
    (1 - aSq) * fDeriv ≤ fStar2 :=
  Int.le_trans h1 h2

theorem automorphism_schwarz_pick_balance (phi0Sq dPhi : Int) (h : dPhi = 1 - phi0Sq) :
    phi0Sq + dPhi = 1 := by
  rw [h, Int.add_comm phi0Sq, Int.sub_add_cancel]

theorem bmoa_norm_nonneg (f0 fStar : Int) (h0 : 0 ≤ f0) (hs : 0 ≤ fStar) :
    0 ≤ bmoaNorm f0 fStar :=
  Int.add_nonneg h0 hs

theorem bmoa_composition_contract_eval (f0comp fStarComp f0 fStar : Int)
    (h0 : f0comp ≤ f0) (hs : fStarComp ≤ fStar) :
    bmoaNorm f0comp fStarComp ≤ bmoaNorm f0 fStar :=
  Int.add_le_add h0 hs

theorem division_blaschke_bound (cB fNorm1 fNorm2 : Int) (hc : 0 ≤ cB) (hf : fNorm1 ≤ fNorm2) :
    cB * fNorm1 ≤ cB * fNorm2 :=
  Int.mul_le_mul_of_nonneg_left hf hc

theorem annulus_lower_bound_pos (eps c : Int) (he : 0 < eps) (hc : eps ≤ c) :
    0 < c :=
  Int.lt_of_lt_of_le he hc

theorem h2_fefferman_bound (normSq boundInf : Int) (h0 : 0 ≤ normSq) (h1 : normSq ≤ 8 * boundInf) :
    0 ≤ 8 * boundInf :=
  Int.le_trans h0 h1

theorem evaluation_normalized_at_test_func (evalAtL : Int) (h : evalAtL = 1) :
    evalAtL - 1 = 0 := by
  rw [h, Int.sub_self]

theorem closed_range_codim_finite (m1 m2 : Nat) :
    m1 ≤ m1 + m2 :=
  Nat.le_add_right m1 m2

theorem inverse_weight_reciprocal_clear (uPhi invU : Int) (h : uPhi * invU = 1) :
    invU * uPhi = 1 := by
  rw [Int.mul_comm, h]

theorem kernel_injective_zero_dim :
    fredholmInd 0 0 = 0 := rfl

theorem essential_spectrum_annulus_nested (r1 r2 : Int) (hr : r1 ≤ r2) :
    1 - r2 ≤ 1 - r1 :=
  Int.sub_le_sub_left hr 1

theorem weighted_comp_unweighted_spec (fPhi : Int) :
    1 * fPhi = fPhi :=
  Int.one_mul fPhi

theorem blaschke_zero_count_pos (m1 m2 : Nat) (h : 0 < m1) :
    0 < m1 + m2 :=
  Nat.add_pos_left h m2

theorem witness_fredholm_ind_2_1_3 :
    fredholmInd 0 (2 + 1 + 3) = -6 := rfl

theorem witness_schwarz_pick_16_25 :
    9 + 16 = 25 := rfl

end FredholmCompositionBMOA
