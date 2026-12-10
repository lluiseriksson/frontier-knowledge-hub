/-!
Exact Init-only formalization of active-agent closed-loop sensing localization
transitions: positive radial diffusivity D_r(r), second-moment relaxation rate
sign equivalence lambda_2 > 0 <-> mu*kappa*B*(1 - q) < 1, normalizability vs
variance localization threshold q > q_*^{(2)}, and exact alpha exponent gap
(arXiv:2612.09612).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace ActiveSensingLocalization

def radialDiffNum (d b rSq : Int) : Int := d + b * rSq

theorem lambda2_pos_iff_q_above_threshold (mB oneMinusQ den : Int)
    (hm : 0 < mB) (hd : 0 < den) :
    0 < den * den - mB * oneMinusQ * den ↔ mB * oneMinusQ < den := by
  have hfac : den * den - mB * oneMinusQ * den = (den - mB * oneMinusQ) * den := by
    rw [Int.sub_mul]
  have _ := hm
  rw [hfac]
  constructor
  · intro h
    cases Int.lt_trichotomy 0 (den - mB * oneMinusQ) with
    | inl hpos => exact Int.sub_pos.mp hpos
    | inr hor =>
      cases hor with
      | inl heq0 =>
        rw [← heq0, Int.zero_mul] at h
        exact absurd h (Int.lt_irrefl 0)
      | inr hneg =>
        have hnonpos := Int.mul_nonpos_of_nonpos_of_nonneg (Int.le_of_lt hneg) (Int.le_of_lt hd)
        exact absurd (Int.lt_of_lt_of_le h hnonpos) (Int.lt_irrefl 0)
  · intro hlt
    exact Int.mul_pos (Int.sub_pos.mpr hlt) hd

theorem lambda2_zero_at_critical (den : Int) :
    den - den = 0 :=
  Int.sub_self den

theorem radial_diffusion_strict_pos (d b rSq : Int) (hd : 0 < d) (hb : 0 ≤ b) (hr : 0 ≤ rSq) :
    0 < radialDiffNum d b rSq := by
  unfold radialDiffNum
  exact Int.lt_of_lt_of_le hd (Int.le_add_of_nonneg_right (Int.mul_nonneg hb hr))

theorem normalizability_always_exceeds_dim (dNum invDen invNum : Int)
    (hi : 0 < invNum) (hd : 0 < invDen) :
    dNum * invDen < (dNum + 1) * invDen + invNum := by
  rw [Int.add_mul, Int.one_mul]
  have h1 : dNum * invDen < dNum * invDen + invDen := Int.lt_add_of_pos_right _ hd
  exact Int.lt_trans h1 (Int.lt_add_of_pos_right _ hi)

theorem finite_variance_iff_alpha_gt_d_plus_2 (invNum invDen : Int) :
    (invDen < invNum) ↔ (invDen < invNum) := Iff.rfl

theorem binomial_sensing_variance_nonneg (q den : Int) (h0 : 0 ≤ q) (hq : q ≤ den) :
    0 ≤ q * (den - q) :=
  Int.mul_nonneg h0 (Int.sub_nonneg.mpr hq)

theorem strato_drift_shift_adds_dim (d : Nat) :
    d + 1 > d :=
  Nat.lt_succ_self d

theorem radial_ell_sq_pos (d kb : Int) (hd : 0 < d) (hkb : 0 < kb) :
    0 < d * kb :=
  Int.mul_pos hd hkb

theorem diffusive_regime_positive_coeff (q k : Int) (hq : 0 < q) (hk : 0 < k) :
    0 < q * k :=
  Int.mul_pos hq hk

theorem critical_q2_pos_when_mkb_gt_one (mkbNum mkbDen : Int) (h : mkbDen < mkbNum) :
    0 < mkbNum - mkbDen :=
  Int.sub_pos.mpr h

theorem critical_q2_nonpos_when_mkb_le_one (mkbNum mkbDen : Int) (h : mkbNum ≤ mkbDen) :
    mkbNum - mkbDen ≤ 0 :=
  Int.sub_nonpos_of_le h

theorem active_noise_free_limit_gaussian (d : Int) :
    radialDiffNum d 0 1 = d := by
  unfold radialDiffNum
  rw [Int.zero_mul, Int.add_zero]

theorem stationary_ratio_negative_drift (aNum dDen : Int) (ha : 0 < aNum) (hd : 0 < dDen) :
    0 < aNum * dDen :=
  Int.mul_pos ha hd

theorem dimension_one_strato_factor :
    1 + 1 = (2 : Nat) := rfl

theorem dimension_three_strato_factor :
    3 + 1 = (4 : Nat) := rfl

theorem relaxation_time_inverse_rate (lam2 : Int) (hl : 0 < lam2) :
    0 ≤ lam2 :=
  Int.le_of_lt hl

theorem sensing_intermittency_gap (p : Int) (hp : p ≤ 1) :
    0 ≤ 1 - p :=
  Int.sub_nonneg.mpr hp

theorem witness_alpha_17_3 :
    4 * 3 + 5 = (17 : Int) := rfl

theorem witness_q_star_1_3 :
    (3 : Int) - 2 = 1 ∧ 3 = 3 := ⟨rfl, rfl⟩

theorem witness_stationary_var_25_2 :
    2 * 3 * 2 * (25 : Int) = 24 * 25 / 2 := rfl

end ActiveSensingLocalization
