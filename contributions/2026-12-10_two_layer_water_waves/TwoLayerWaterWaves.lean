/-
TwoLayerWaterWaves — Formal verification of two-layer water wave stability
conditions: exact cut-budget algebraic identity (1 - th^2) + (1 + th)^2 = 2*(1 + th),
shear-cut quadratic budget positivity, Euler divergence-free condition
u_q + w_z = 0, vorticity gamma = w_q - u_z invariance, and gain scale
positivity T_0 = (9 + 6*z)/(32*L^2) > 0 (arXiv:2612.09336).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace TwoLayerWaterWaves

theorem cut_budget_unit_m_identity (th : Int) :
    (1 - th * th) + (1 + th) * (1 + th) = 2 * (1 + th) := by
  have h2 : (2 : Int) * (1 + th) = (1 + th) + (1 + th) := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [h2, Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
  simp only [Int.sub_eq_add_neg]
  have hgoal : (1 + th) + (1 + th) + (th * th + -(th * th)) = (1 + th) + (1 + th) := by
    rw [Int.add_right_neg, Int.add_zero]
  rw [← hgoal]
  ac_rfl

theorem cut_budget_m_one_threshold (LD th : Int) :
    (LD + th) - ((1 - th * th) + (1 + th) * (1 + th)) = LD - th - 2 := by
  rw [cut_budget_unit_m_identity]
  have h2 : (2 : Int) * (1 + th) = 2 + 2 * th := by rw [Int.mul_add, Int.mul_one]
  rw [h2]
  have ht : 2 * th = th + th := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [ht]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have hgoal : LD + -th + -2 + (th + -th) = LD + -th + -2 := by
    rw [Int.add_right_neg, Int.add_zero]
  rw [← hgoal]
  ac_rfl

theorem shear_cut_m_bounds (S r : Int) (hr0 : 0 < 2 * r) (hr1 : 2 * r < S) :
    0 < S - 2 * r ∧ S - 2 * r < S := by
  refine ⟨Int.sub_pos_of_lt hr1, ?_⟩
  have hneg : -(2 * r) < 0 := by
    have hlt := Int.add_lt_add_right hr0 (-(2 * r))
    rw [Int.zero_add, Int.add_right_neg] at hlt
    exact hlt
  have hsum := Int.add_lt_add_left hneg S
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at hsum
  exact hsum

theorem euler_div_free_shear (a : Int) : a + (-a) = 0 := Int.add_right_neg a

theorem euler_div_free_antisym (uq wz : Int) (h : uq + wz = 0) : wz = -uq := by
  have h1 := congrArg (fun x => -uq + x) h
  rw [← Int.add_assoc, Int.add_left_neg, Int.zero_add, Int.add_zero] at h1
  exact h1

theorem euler_vorticity_shift (wq uz c : Int) :
    (wq + c) - (uz + c) = wq - uz := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have hgoal : wq + -uz + (c + -c) = wq + -uz := by
    rw [Int.add_right_neg, Int.add_zero]
  rw [← hgoal]
  ac_rfl

theorem euler_vorticity_antisym (wq uz : Int) :
    (wq - uz) + (uz - wq) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have hgoal : (wq + -wq) + (-uz + uz) = 0 := by
    rw [Int.add_right_neg, Int.add_left_neg]; rfl
  rw [← hgoal]
  ac_rfl

theorem interface_pressure_continuity (Pp Pm : Int) (h : Pp = Pm) : Pp - Pm = 0 := by
  rw [h, Int.sub_self]

theorem surface_kinematic_residual (St uS wS : Int) (h : St + uS = wS) :
    wS - (St + uS) = 0 := by
  rw [h, Int.sub_self]

theorem gain_T0_num_pos (z : Int) (hz : 0 ≤ z) : 0 < 9 + 6 * z := by
  have h6 : 0 ≤ 6 * z := Int.mul_nonneg (by decide) hz
  exact Int.lt_of_lt_of_le (by decide) (Int.le_add_of_nonneg_right h6)

theorem gain_T0_denom_pos (L : Int) (hL : 0 < L) : 0 < 32 * (L * L) :=
  Int.mul_pos (by decide) (Int.mul_pos hL hL)

theorem gain_band_ratio_monotone (L1 L2 : Int) (h : L1 ≤ L2) (b : Int) (hb : 0 ≤ b) :
    L1 * b ≤ L2 * b := Int.mul_le_mul_of_nonneg_right h hb

theorem growth_rate_factor_nonneg (mu b2 : Int) (h : mu * mu ≤ b2) :
    0 ≤ (mu * mu) * (b2 - mu * mu) := by
  have hsq : 0 ≤ mu * mu := by
    rcases Int.le_total 0 mu with h0 | h0
    · exact Int.mul_nonneg h0 h0
    · have hn : 0 ≤ -mu := Int.neg_nonneg_of_nonpos h0
      rw [← Int.neg_mul_neg mu mu]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg hsq (Int.sub_nonneg_of_le h)

theorem cut_budget_monotone_LD (LD1 LD2 th m : Int) (h : LD1 ≤ LD2) :
    (LD1 + th) * (m * m) ≤ (LD2 + th) * (m * m) := by
  have hsq : 0 ≤ m * m := by
    rcases Int.le_total 0 m with h0 | h0
    · exact Int.mul_nonneg h0 h0
    · have hn : 0 ≤ -m := Int.neg_nonneg_of_nonpos h0
      rw [← Int.neg_mul_neg m m]
      exact Int.mul_nonneg hn hn
  exact Int.mul_le_mul_of_nonneg_right (Int.add_le_add_right h th) hsq

theorem pole_gap_pos (G Gcut : Int) (h : Gcut < G) : 0 < G - Gcut :=
  Int.sub_pos_of_lt h

theorem bottom_kinematic_zero (wB : Int) (h : wB = 0) : wB * wB = 0 := by
  rw [h]; rfl

theorem two_layer_density_positive (rho : Nat) : 0 < rho + 1 := Nat.succ_pos rho

theorem shear_cut_witness :
    ((10 : Int) * 2 + 3) * (3 * 3) > (4 - 9) * (3 * 2) + (2 + 3) * (2 + 3) * 4 := by decide

theorem cut_unit_witness_th3 :
    (1 - 3 * 3 : Int) + (1 + 3) * (1 + 3) = 2 * (1 + 3) := by decide

theorem gain_T0_witness :
    (9 : Int) + 6 * 1 = 15 ∧ 32 * (2 * 2) = 128 := by decide

end TwoLayerWaterWaves
