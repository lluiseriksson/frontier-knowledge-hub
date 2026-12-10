namespace GyroradiusImpurityScreen

theorem zero_flux_balance_cleared (D invLn DT invLT Vp : Int)
    (h : D * invLn + DT * invLT + Vp = 0) :
    D * invLn = -(DT * invLT + Vp) := by
  have h1 : D * invLn = (D * invLn + (DT * invLT + Vp)) - (DT * invLT + Vp) := by
    simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  have h2 : D * invLn + (DT * invLT + Vp) = 0 := by
    rw [← Int.add_assoc]
    exact h
  rw [h1, h2, Int.zero_sub]

theorem peaking_factor_cleared (D pf R DT invLT Vp : Int)
    (h : pf * D = -(DT * (R * invLT) + R * Vp)) :
    pf * D + DT * (R * invLT) + R * Vp = 0 := by
  have hL : pf * D + DT * (R * invLT) + R * Vp =
      pf * D + (DT * (R * invLT) + R * Vp) := Int.add_assoc _ _ _
  rw [hL, h, Int.add_left_neg]

theorem outward_screening_positive_pf (DT D R invLT Vp pf : Int)
    (hD : 0 <= D) (hDT : DT <= 0) (hR : 0 <= R) (hT : 0 <= invLT) (hVp : Vp <= 0)
    (hpf : pf * D = -(DT * (R * invLT)) + -(R * Vp)) :
    0 <= pf * D := by
  have _guard := hD
  rw [hpf]
  have h1 : 0 <= -(DT * (R * invLT)) := by
    have hnd : 0 <= -DT := by
      have ht := Int.add_le_add_right hDT (-DT)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hm : -(DT * (R * invLT)) = (-DT) * (R * invLT) := by rw [Int.neg_mul]
    rw [hm]
    exact Int.mul_nonneg hnd (Int.mul_nonneg hR hT)
  have h2 : 0 <= -(R * Vp) := by
    have hnv : 0 <= -Vp := by
      have ht := Int.add_le_add_right hVp (-Vp)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hm : -(R * Vp) = R * (-Vp) := by rw [Int.mul_neg]
    rw [hm]
    exact Int.mul_nonneg hR hnv
  exact Int.add_nonneg h1 h2

theorem gyroradius_squared_ratio_order (mZ Z mi : Int)
    (hm : mZ <= Z * Z * mi) :
    0 <= Z * Z * mi - mZ :=
  Int.sub_nonneg_of_le hm

theorem kinetic_energy_sum_positive (muB halfMv2 : Int)
    (h1 : 0 <= muB) (h2 : 0 <= halfMv2) :
    0 <= muB + halfMv2 :=
  Int.add_nonneg h1 h2

theorem pitch_angle_drift_split (muB eps : Int) (h : muB <= eps) :
    0 <= eps - muB :=
  Int.sub_nonneg_of_le h

theorem maxwellian_centered_energy_balance (e1 e2 e3 mean3 : Int)
    (h : e1 + e2 + e3 = mean3) :
    (e1 + e2 + e3) - mean3 = 0 := by
  rw [h, Int.sub_self]

theorem subthermal_threshold_sign (twoEps threeTi : Int)
    (h : twoEps < threeTi) :
    twoEps - threeTi < 0 := by
  have h1 := Int.add_lt_add_right h (-threeTi)
  rw [Int.add_right_neg] at h1
  simpa only [Int.sub_eq_add_neg] using h1

theorem superthermal_threshold_sign (twoEps threeTi : Int)
    (h : threeTi < twoEps) :
    0 < twoEps - threeTi :=
  Int.sub_pos_of_lt h

theorem magnetic_drift_coefficient_identity (muGradB eps muB curv : Int) :
    (muGradB + 2 * (eps - muB) * curv) - muGradB = 2 * (eps - muB) * curv := by
  have hL : (muGradB + 2 * (eps - muB) * curv) - muGradB =
      2 * (eps - muB) * curv + (muGradB + -muGradB) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero]

theorem species_flux_additivity (g1 g2 g3 : Int) :
    (g1 + g2) + g3 = g1 + (g2 + g3) :=
  Int.add_assoc g1 g2 g3

theorem screening_vs_pinch_gap (pfD diffTerm pinchTerm : Int)
    (h : pfD = diffTerm + pinchTerm) (hp : 0 <= pinchTerm) :
    diffTerm <= pfD := by
  rw [h]
  have h1 := Int.add_le_add_left hp diffTerm
  simpa only [Int.add_zero] using h1

theorem gyro_scale_square_positive (Z : Nat) (hZ : 1 <= Z) :
    1 <= Z * Z :=
  Nat.mul_le_mul hZ hZ

theorem heavy_impurity_charge_monotone (Z1 Z2 m : Nat) (hZ : Z1 <= Z2) :
    m * Z1 * Z1 <= m * Z2 * Z2 := by
  have h1 : Z1 * Z1 <= Z2 * Z2 := Nat.mul_le_mul hZ hZ
  have h2 : m * (Z1 * Z1) <= m * (Z2 * Z2) := Nat.mul_le_mul_left m h1
  simpa only [Nat.mul_assoc] using h2

theorem zero_density_gradient_flat (D invLT Vp flux : Int)
    (h : flux = D * 0 + invLT + Vp) :
    flux = invLT + Vp := by
  rw [h, Int.mul_zero, Int.zero_add]

theorem exb_drift_cross_antisym (bx py by0 px : Int) :
    (bx * py - by0 * px) + (by0 * px - bx * py) = 0 := by
  have hL : (bx * py - by0 * px) + (by0 * px - bx * py) =
      (bx * py + -(bx * py)) + (by0 * px + -(by0 * px)) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem impurity_dilution_conservation (nZ Z nI nE : Int)
    (h : Z * nZ + nI = nE) :
    nI = nE - Z * nZ := by
  have h1 : nI = (Z * nZ + nI) - Z * nZ := by
    simp only [Int.sub_eq_add_neg]
    have hL : Z * nZ + nI + -(Z * nZ) = nI + (Z * nZ + -(Z * nZ)) := by ac_rfl
    rw [hL, Int.add_right_neg, Int.add_zero]
  rw [h1, h]

theorem flux_surface_avg_linear (a b w : Int) :
    w * (a + b) = w * a + w * b :=
  Int.mul_add w a b

theorem turbulent_diffusion_nonneg (D invLn : Int)
    (hD : 0 <= D) (hL : 0 <= invLn) :
    0 <= D * invLn :=
  Int.mul_nonneg hD hL

theorem normalized_peaking_scale (R Ln pf : Int) (h : pf * Ln = R) :
    Ln * pf = R := by
  rw [Int.mul_comm]
  exact h

end GyroradiusImpurityScreen
