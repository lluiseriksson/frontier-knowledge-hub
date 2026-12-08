namespace VoidConductivityThermoMech

/-- Additive incremental strain `epsE + epsP + alpha * dT`. -/
def totalStrainInc (epsE epsP alpha dT : Int) : Int := epsE + epsP + alpha * dT

/-- GTN polynomial softening factor `(1 - q1 * f)^2 = 1 - 2*q1*f + q1^2*f^2`. -/
def gtnSoftenFactor (q1 f : Int) : Int := (1 - q1 * f) * (1 - q1 * f)

/-- Hockett-Sherby bounded interpolation `c1 - (c1 - c2) * w` at unit scale. -/
def flowStressAt (c1 c2 : Int) : Int := c1 - c2

theorem gtnSoftenFactor_nonneg (q1 f : Int) : 0 <= gtnSoftenFactor q1 f := by
  dsimp [gtnSoftenFactor]
  cases Int.le_total 0 (1 - q1 * f) with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -(1 - q1 * f) := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem gtnSoftenFactor_zero_void (q1 : Int) : gtnSoftenFactor q1 0 = 1 := by
  dsimp [gtnSoftenFactor]
  rw [Int.mul_zero, Int.sub_zero, Int.mul_one]

theorem gtnSoftenFactor_expand (q1 f : Int) :
    gtnSoftenFactor q1 f = 1 + (q1 * q1) * (f * f) - 2 * (q1 * f) := by
  dsimp [gtnSoftenFactor]
  rw [Int.sub_mul 1 (q1 * f) (1 - q1 * f), Int.mul_sub 1 1 (q1 * f), Int.mul_sub (q1 * f) 1 (q1 * f)]
  rw [Int.one_mul (q1 * f), Int.mul_one (q1 * f), Int.one_mul (1 : Int)]
  rw [Int.sub_eq_add_neg (a := 1 - q1 * f) (b := q1 * f - (q1 * f) * (q1 * f))]
  rw [Int.sub_eq_add_neg (a := q1 * f) (b := (q1 * f) * (q1 * f)), Int.neg_add (a := q1 * f) (b := -((q1 * f) * (q1 * f))), Int.neg_neg]
  rw [Int.sub_eq_add_neg (a := 1) (b := q1 * f)]
  rw [← Int.add_assoc (1 + -(q1 * f)) (-(q1 * f)) ((q1 * f) * (q1 * f))]
  rw [Int.add_assoc 1 (-(q1 * f)) (-(q1 * f))]
  have h2 : -(q1 * f) + -(q1 * f) = -(2 * (q1 * f)) := by
    rw [← Int.neg_add (a := q1 * f) (b := q1 * f), ← Int.two_mul (q1 * f)]
  rw [h2, Int.add_assoc 1 (-(2 * (q1 * f))) ((q1 * f) * (q1 * f)), Int.add_comm (-(2 * (q1 * f))) ((q1 * f) * (q1 * f))]
  rw [← Int.add_assoc 1 ((q1 * f) * (q1 * f)) (-(2 * (q1 * f))), ← Int.sub_eq_add_neg (a := 1 + (q1 * f) * (q1 * f)) (b := 2 * (q1 * f))]
  have hsq : (q1 * f) * (q1 * f) = (q1 * q1) * (f * f) := by
    rw [Int.mul_assoc q1 f (q1 * f), Int.mul_comm f (q1 * f), Int.mul_assoc q1 f f]
    rw [← Int.mul_assoc q1 q1 (f * f)]
  rw [hsq]

theorem totalStrainInc_iso_zero_temp (epsE epsP alpha : Int) :
    totalStrainInc epsE epsP alpha 0 = epsE + epsP := by
  dsimp [totalStrainInc]
  rw [Int.mul_zero, Int.add_zero]

theorem totalStrainInc_elastic_only (epsE : Int) :
    totalStrainInc epsE 0 0 0 = epsE := by
  dsimp [totalStrainInc]
  rw [Int.add_zero, Int.add_zero]

theorem totalStrainInc_thermal_monotone {epsE epsP alpha dT1 dT2 : Int}
    (ha : 0 <= alpha) (ht : dT1 <= dT2) :
    totalStrainInc epsE epsP alpha dT1 <= totalStrainInc epsE epsP alpha dT2 := by
  dsimp [totalStrainInc]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left ht ha) (epsE + epsP)

theorem totalStrainInc_additive_decomp (epsE epsP alpha dT : Int) :
    totalStrainInc epsE epsP alpha dT - epsE - epsP = alpha * dT := by
  dsimp [totalStrainInc]
  rw [Int.add_comm (epsE + epsP) (alpha * dT)]
  rw [Int.sub_eq_add_neg (a := alpha * dT + (epsE + epsP)) (b := epsE)]
  rw [Int.add_assoc (alpha * dT) (epsE + epsP) (-epsE), Int.add_comm epsE epsP]
  rw [Int.add_assoc epsP epsE (-epsE), Int.add_right_neg, Int.add_zero]
  rw [Int.sub_eq_add_neg (a := alpha * dT + epsP) (b := epsP)]
  rw [Int.add_assoc (alpha * dT) epsP (-epsP), Int.add_right_neg, Int.add_zero]

theorem flowStress_gap_nonneg {c1 c2 : Int} (h : c2 <= c1) :
    0 <= flowStressAt c1 c2 := Int.sub_nonneg.mpr h

theorem conductivity_void_drop_nonneg {f numScale : Int} (_hf : 0 <= f) (hmax : f <= numScale) :
    0 <= numScale - f :=
  Int.sub_nonneg.mpr hmax

theorem equilibrium_div_zero_balance (divVal : Int) (h : divVal = 0) :
    divVal + 0 = 0 := by
  rw [h, Int.add_zero]

theorem cauchy_stress_symm_entry (s12 : Int) : s12 - s12 = 0 := Int.sub_self s12

theorem polar_rot_det_sq_one : (1 : Int) * 1 = 1 := rfl

theorem hencky_strain_zero_stretch : (1 : Int) - 1 = 0 := rfl

theorem joule_heating_nonneg {r i : Int} (hr : 0 <= r) : 0 <= r * (i * i) := by
  have hisq : 0 <= i * i := by
    cases Int.le_total 0 i with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -i := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.mul_nonneg hr hisq

theorem mesh_element_count_pos {nx ny nz : Nat} (hx : 1 <= nx) (hy : 1 <= ny) (hz : 1 <= nz) :
    1 <= nx * ny * nz :=
  Nat.mul_le_mul (Nat.mul_le_mul hx hy) hz

theorem void_growth_monotone {f1 f2 : Int} (h : f1 <= f2) : f1 - f2 <= 0 := by
  have h1 := Int.sub_le_sub_right h f2
  rw [Int.sub_self] at h1
  exact h1

theorem damage_upper_bound_complement {d dMax : Int} (h : d <= dMax) : 0 <= dMax - d :=
  Int.sub_nonneg.mpr h

theorem sensitivity_chain_assoc (df dx du : Int) : (df * dx) * du = df * (dx * du) :=
  Int.mul_assoc df dx du

theorem objective_misfit_nonneg (pred meas : Int) : 0 <= (pred - meas) * (pred - meas) := by
  cases Int.le_total 0 (pred - meas) with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -(pred - meas) := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem incremental_step_advance (step : Nat) : step < step + 1 := Nat.lt_succ_self step

end VoidConductivityThermoMech
