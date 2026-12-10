/-!
Exact Init-only formalization of kappa(R,T) gravity degeneracy, trace-anomaly invariance,
vacuum saturation bound, and fold-before-criticality identities (arXiv:2612.09824).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace KappaRTGravity

def effDensityNum (kappa rho : Int) : Int := kappa * rho

def effPressureNum (kappa p : Int) : Int := kappa * p

def exchangeShift (kappa kappa0 : Int) : Int := kappa - kappa0

def vacEffScaled (rho rhoF : Int) : Int := rho * (rhoF - 2 * rho)

def phiScaled (e p eCs2 : Int) : Int := 2 * e - 3 * p - 3 * eCs2

def traceFluid (e p : Int) : Int := e - 3 * p

theorem const_w_degeneracy (kappa rho wNum wDen p : Int) (hw : p * wDen = rho * wNum) :
    effPressureNum kappa p * wDen = effDensityNum kappa rho * wNum := by
  unfold effPressureNum effDensityNum
  calc
    kappa * p * wDen = kappa * (p * wDen) := by rw [Int.mul_assoc]
    _ = kappa * (rho * wNum) := by rw [hw]
    _ = kappa * rho * wNum := by rw [Int.mul_assoc]

theorem trace_anomaly_invariance_cross (kappa e p : Int) :
    effDensityNum kappa e * (3 * effPressureNum kappa p) - effPressureNum kappa p * (3 * effDensityNum kappa e) = 0 := by
  unfold effDensityNum effPressureNum
  have h1 : kappa * e * (3 * (kappa * p)) = kappa * p * (3 * (kappa * e)) := by ac_rfl
  rw [h1, Int.sub_self]

theorem trace_anomaly_identity_cross (e p : Int) :
    3 * (e - p * 3) = 3 * e - 9 * p := by
  have h : (3 : Int) * (p * 3) = 9 * p := by
    have c9 : (3 : Int) * 3 = 9 := rfl
    have s : (3 : Int) * (p * 3) = (3 * 3) * p := by ac_rfl
    rw [s, c9]
  rw [Int.mul_sub, h]

theorem exchange_decomposition (kappa kappa0 T : Int) :
    kappa * T = kappa0 * T + exchangeShift kappa kappa0 * T := by
  unfold exchangeShift
  rw [Int.sub_mul, Int.sub_eq_add_neg, Int.add_comm (kappa * T) (-(kappa0 * T)),
    ← Int.add_assoc, Int.add_right_neg, Int.zero_add]

theorem exchange_vanishes_at_gr (kappa0 : Int) :
    exchangeShift kappa0 kappa0 = 0 := by
  unfold exchangeShift
  exact Int.sub_self kappa0

theorem linear_kappa_at_zero (kappa0 : Int) :
    kappa0 * (2 - 0) = 2 * kappa0 := by
  rw [Int.sub_zero, Int.mul_comm]

theorem linear_kappa_vanishes_at_critical (kappa0 rhoF : Int) :
    kappa0 * (2 * rhoF - 2 * rhoF) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem vacuum_cap_square_completion (rho rhoF : Int) :
    rhoF * rhoF - 8 * vacEffScaled rho rhoF = (4 * rho - rhoF) * (4 * rho - rhoF) := by
  unfold vacEffScaled
  have c8_2 : (8 : Int) * 2 = 16 := rfl
  have c4_4 : (4 : Int) * 4 = 16 := rfl
  have c4p4 : (4 : Int) + 4 = 8 := rfl
  have hl : rhoF * rhoF - 8 * (rho * (rhoF - 2 * rho))
      = 16 * (rho * rho) + (-(8 * (rho * rhoF)) + rhoF * rhoF) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.mul_add rho rhoF (-(2 * rho)), Int.mul_neg, Int.mul_add, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have t1 : 8 * (rho * (2 * rho)) = 16 * (rho * rho) := by
      have s : 8 * (rho * (2 * rho)) = (8 * 2) * (rho * rho) := by ac_rfl
      rw [s, c8_2]
    rw [t1]
    ac_rfl
  have hr : (4 * rho - rhoF) * (4 * rho - rhoF)
      = 16 * (rho * rho) + (-(8 * (rho * rhoF)) + rhoF * rhoF) := by
    rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add]
    rw [Int.mul_neg, Int.neg_mul, Int.neg_mul_neg]
    have t16 : 4 * rho * (4 * rho) = 16 * (rho * rho) := by
      have s : 4 * rho * (4 * rho) = (4 * 4) * (rho * rho) := by ac_rfl
      rw [s, c4_4]
    have t8 : -(4 * rho * rhoF) + -(rhoF * (4 * rho)) = -(8 * (rho * rhoF)) := by
      have s1 : 4 * rho * rhoF = 4 * (rho * rhoF) := by ac_rfl
      have s2 : rhoF * (4 * rho) = 4 * (rho * rhoF) := by ac_rfl
      rw [s1, s2, ← Int.neg_add, ← Int.add_mul, c4p4]
    rw [t16, Int.add_assoc, ← Int.add_assoc (-(4 * rho * rhoF)), t8]
  rw [hl, hr]

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg_of_nonpos h
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem vacuum_cap_inequality (rho rhoF : Int) :
    8 * vacEffScaled rho rhoF ≤ rhoF * rhoF := by
  have hsq : 0 ≤ (4 * rho - rhoF) * (4 * rho - rhoF) := int_sq_nonneg (4 * rho - rhoF)
  rw [← vacuum_cap_square_completion rho rhoF] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem vacuum_cap_equality_witness (rhoF : Int) :
    8 * vacEffScaled rhoF (4 * rhoF) = (4 * rhoF) * (4 * rhoF) := by
  unfold vacEffScaled
  have c8 : (4 : Int) - 2 = 2 := rfl
  have h1 : 4 * rhoF - 2 * rhoF = (4 - 2) * rhoF := (Int.sub_mul 4 2 rhoF).symm
  rw [h1, c8]
  have c16a : (8 : Int) * 2 = 16 := rfl
  have c16b : (4 : Int) * 4 = 16 := rfl
  have t1 : 8 * (rhoF * (2 * rhoF)) = (8 * 2) * (rhoF * rhoF) := by ac_rfl
  have t2 : 4 * rhoF * (4 * rhoF) = (4 * 4) * (rhoF * rhoF) := by ac_rfl
  rw [t1, t2, c16a, c16b]

theorem phi_minus_trace_identity (e p eCs2 : Int) :
    phiScaled e p eCs2 - traceFluid e p = e - 3 * eCs2 := by
  unfold phiScaled traceFluid
  have c2 : (2 : Int) = 1 + 1 := rfl
  have h2e : 2 * e = e + e := by rw [c2, Int.add_mul, Int.one_mul]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  rw [h2e]
  have hgroup : (e + e + -(3 * p) + -(3 * eCs2)) + (-e + 3 * p)
      = (e + -e) + (-(3 * p) + 3 * p) + (e + -(3 * eCs2)) := by ac_rfl
  rw [hgroup, Int.add_right_neg, Int.add_left_neg, Int.zero_add, Int.zero_add]

theorem fold_precedes_critical_gap (e p eCs2 : Int) (hsub : 3 * eCs2 ≤ e) :
    traceFluid e p ≤ phiScaled e p eCs2 := by
  have hnonneg : 0 ≤ e - 3 * eCs2 := Int.sub_nonneg.mpr hsub
  rw [← phi_minus_trace_identity e p eCs2] at hnonneg
  exact Int.le_of_sub_nonneg hnonneg

theorem fold_equals_trace_at_stiff_speed (e p : Int) (hcs : 3 * (e / 3) = e) :
    phiScaled e p (e / 3) = traceFluid e p := by
  have h := phi_minus_trace_identity e p (e / 3)
  rw [hcs, Int.sub_self] at h
  exact Int.eq_of_sub_eq_zero h

theorem linear_effective_density_zero (rhoF : Int) :
    vacEffScaled 0 rhoF = 0 := by
  unfold vacEffScaled
  exact Int.zero_mul (rhoF - 2 * 0)

theorem linear_effective_density_root (rhoF : Int) :
    vacEffScaled rhoF (2 * rhoF) = 0 := by
  unfold vacEffScaled
  rw [Int.sub_self, Int.mul_zero]

theorem beta_numerator_identity (n : Int) :
    3 * n = 4 * (3 * n) / 4 := by
  have h1 : (4 : Int) * (3 * n) = (3 * n) * 4 := Int.mul_comm 4 (3 * n)
  rw [h1, Int.mul_ediv_cancel (3 * n) (by decide)]

theorem effective_trace_linearity (kappa rho p : Int) :
    effDensityNum kappa rho - 3 * effPressureNum kappa p = kappa * traceFluid rho p := by
  unfold effDensityNum effPressureNum traceFluid
  rw [Int.mul_sub]
  have h : 3 * (kappa * p) = kappa * (3 * p) := by ac_rfl
  rw [h]

theorem witness_vac_cap_concrete :
    8 * vacEffScaled 25 100 = 100 * 100 := rfl

theorem witness_fold_gap_concrete :
    traceFluid 30 5 < phiScaled 30 5 (30 / 9) := by decide

end KappaRTGravity
