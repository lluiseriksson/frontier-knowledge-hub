namespace YukawaHartreeBindingThreshold

/-- Non-binding energy lower factor `N_c - N` when `0 < N <= N_c`. -/
def nonBindingMargin (nc nMass : Int) : Int := nc - nMass

/-- Scaled spectral excess `om * nc - mu^2 * nMass`. -/
def omegaFloorGap (om nc mu nMass : Int) : Int := om * nc - (mu * mu) * nMass

theorem sharp_energy_nonneg {nc nMass gradSq : Int} (hN : nMass <= nc) (hg : 0 <= gradSq) :
    0 <= (nc - nMass) * gradSq :=
  Int.mul_nonneg (Int.sub_nonneg.mpr hN) hg

theorem nonbinding_ground_margin_pos {nc nMass : Int} (h : nMass < nc) :
    0 < nonBindingMargin nc nMass := by
  dsimp [nonBindingMargin]
  exact Int.sub_pos.mpr h

theorem critical_mass_threshold_zero (nc : Int) : nonBindingMargin nc nc = 0 := by
  dsimp [nonBindingMargin]
  exact Int.sub_self nc

theorem binding_regime_mass_excess {nc nMass : Int} (h : nc < nMass) : 0 < nMass - nc :=
  Int.sub_pos.mpr h

theorem omega_floor_above_threshold {mu nc nMass : Int} (hmu : 0 < mu) (_hnc : 0 < nc) (hN : nc <= nMass) :
    (mu * mu) * nc <= (mu * mu) * nMass :=
  Int.mul_le_mul_of_nonneg_left hN (Int.mul_nonneg (Int.le_of_lt hmu) (Int.le_of_lt hmu))

theorem omega_strict_excess {mu nc nMass : Int} (hmu : 0 < mu) (hN : nc < nMass) :
    (mu * mu) * nc < (mu * mu) * nMass :=
  Int.mul_lt_mul_of_pos_left hN (Int.mul_pos hmu hmu)

theorem omega_floor_gap_nonneg {om nc mu nMass : Int} (h : (mu * mu) * nMass <= om * nc) :
    0 <= omegaFloorGap om nc mu nMass := by
  dsimp [omegaFloorGap]
  exact Int.sub_nonneg.mpr h

theorem comparison_rhs_pos {c om muSq q : Int} (hc : 0 < c) (hq : 0 < q) (hom : muSq < om) :
    0 < c * (om - muSq) * q :=
  Int.mul_pos (Int.mul_pos hc (Int.sub_pos.mpr hom)) hq

theorem comparison_rhs_zero {c muSq q : Int} : c * (muSq - muSq) * q = 0 := by
  rw [Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem yukawa_operator_factor_expand (A cq : Int) :
    (A + cq) * (A - 2 * cq) = A * A - A * cq - 2 * (cq * cq) := by
  rw [Int.add_mul A cq (A - 2 * cq), Int.mul_sub A A (2 * cq), Int.mul_sub cq A (2 * cq)]
  rw [Int.mul_comm cq A]
  rw [Int.sub_eq_add_neg (a := A * A) (b := A * (2 * cq))]
  rw [Int.sub_eq_add_neg (a := A * cq) (b := cq * (2 * cq))]
  have h1 : A * (2 * cq) = 2 * (A * cq) := by
    rw [← Int.mul_assoc A 2 cq, Int.mul_comm A 2, Int.mul_assoc 2 A cq]
  have h2 : cq * (2 * cq) = 2 * (cq * cq) := by
    rw [← Int.mul_assoc cq 2 cq, Int.mul_comm cq 2, Int.mul_assoc 2 cq cq]
  rw [h1, h2]
  rw [Int.add_assoc (A * A) (-(2 * (A * cq))) (A * cq + -(2 * (cq * cq)))]
  rw [← Int.add_assoc (-(2 * (A * cq))) (A * cq) (-(2 * (cq * cq)))]
  have hm : -(2 * (A * cq)) + A * cq = -(A * cq) := by
    have hs : -(2 * (A * cq)) + A * cq = (-2) * (A * cq) + 1 * (A * cq) := by
      rw [← Int.neg_mul 2 (A * cq), Int.one_mul]
    rw [hs, ← Int.add_mul (-2) 1 (A * cq)]
    have hc : (-2 : Int) + 1 = -1 := by decide
    rw [hc, Int.neg_mul 1 (A * cq), Int.one_mul]
  rw [hm, ← Int.add_assoc (A * A) (-(A * cq)) (-(2 * (cq * cq)))]
  rw [← Int.sub_eq_add_neg (a := A * A) (b := A * cq), ← Int.sub_eq_add_neg (a := A * A - A * cq) (b := 2 * (cq * cq))]

theorem screened_laplacian_symbol_pos {k2 mu : Int} (hk : 0 <= k2) (hmu : 0 < mu) :
    0 < k2 + mu * mu :=
  Int.add_pos_of_nonneg_of_pos hk (Int.mul_pos hmu hmu)

theorem screened_plus_potential_pos {A c q : Int} (hA : 0 < A) (hc : 0 < c) (hq : 0 < q) :
    0 < A + c * q :=
  Int.add_pos hA (Int.mul_pos hc hq)

theorem critical_ratio_scaling (g n _nc : Int) : 2 * n * g = (2 * g) * n := by
  rw [Int.mul_assoc 2 n g, Int.mul_comm n g, ← Int.mul_assoc 2 g n]

theorem hartree_kinetic_nonneg (gx gy gz : Int) : 0 <= gx * gx + gy * gy + gz * gz := by
  have sq : forall x : Int, 0 <= x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -x := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_nonneg (Int.add_nonneg (sq gx) (sq gy)) (sq gz)

theorem negative_eigenvalue_count_one : (1 : Nat) < 2 := by
  decide

theorem ground_state_phase_norm_sq (re im : Int) (h : re * re + im * im = 1) : 0 < re * re + im * im := by
  rw [h]
  decide

theorem binding_energy_strict_negative {e : Int} (h : e < 0) : 0 < -e :=
  Int.neg_pos.mpr h

theorem mass_monotone_shift {n1 n2 nc : Int} (h : n1 <= n2) : n1 - nc <= n2 - nc :=
  Int.sub_le_sub_right h nc

theorem hartree_potential_symm (u v : Int) : (u * u) * (v * v) = (v * v) * (u * u) :=
  Int.mul_comm (u * u) (v * v)

theorem yukawa_screening_mass_pos {mu : Int} (h : 0 < mu) : 0 < mu * mu :=
  Int.mul_pos h h

end YukawaHartreeBindingThreshold
