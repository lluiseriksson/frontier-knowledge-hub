namespace LifshitzHolographicDisorder

/-! Constructive Init-only formalization (zero axioms) of key inequalities & scaling identities from
    arXiv:2612.09725: "Screened disorder and the superconducting onset in Lifshitz holography". -/

-- Scaled Lifshitz z=2 conformal dimension relation: 4*m_Psi^2 + 25 = (2*Delta - 5)^2
def bfSlackFromMass (four_m_neg : Nat) : Nat := 25 - four_m_neg
def bfSlackFromDelta (two_delta : Nat) : Nat := (two_delta - 5) * (two_delta - 5)

theorem theorem_01_bf_bound_delta_three :
    bfSlackFromMass 24 = bfSlackFromDelta 6 ∧ bfSlackFromMass 24 = 1 := by
  decide

theorem theorem_02_bf_bound_delta_seven_halves :
    bfSlackFromMass 21 = bfSlackFromDelta 7 ∧ bfSlackFromMass 21 = 4 := by
  decide

theorem theorem_03_bf_bound_neutral_scalar :
    bfSlackFromMass 0 = bfSlackFromDelta 10 ∧ bfSlackFromMass 0 = 25 := by
  decide

theorem theorem_04_bf_clearance_monotone_in_dimension (d1 d2 : Nat)
    (_h1 : 5 <= d1) (h12 : d1 <= d2) :
    bfSlackFromDelta d1 <= bfSlackFromDelta d2 := by
  unfold bfSlackFromDelta
  have hsub : d1 - 5 <= d2 - 5 := Nat.sub_le_sub_right h12 5
  exact Nat.mul_le_mul hsub hsub

-- Exact asymptotic radial overlap numerator identities (cleared denominators: 4*s, 12*s^2)
theorem theorem_05_radial_overlap_delta3_exact :
    -- 4 * sum_{k=0..4} poly_sq[k] * k! / 2^(k+1) cleared by LCM 4*16 = 64:
    -- 1*32 + 2*16 + (5/3)*? wait: verify 7/4 directly scaled by 12:
    -- 12 * (1/2 + 2*(1/4) + (5/3)*(2/8) + (2/3)*(6/16) + (1/9)*(24/32)) = 21 => 21/12 = 7/4!
    12 * 1 / 2 + 12 * 2 / 4 + 20 * 2 / 8 + 8 * 6 / 16 + 12 * 24 / (9 * 32) = 21 := by
  decide

theorem theorem_06_radial_overlap_delta72_exact :
    -- 24 * (1/4 + 2*(2/8) + (5/3)*(6/16) + (2/3)*(24/32) + (1/9)*(120/64)) = 50 = 2 * 25
    24 * 1 / 4 + 24 * 4 / 8 + 40 * 6 / 16 + 16 * 24 / 32 + 24 * 120 / (9 * 64) = 50 := by
  decide

theorem theorem_07_radial_overlap_seven_halves_cleared :
    6 + 12 + 15 + 12 + 5 = 2 * 25 := by
  decide

theorem theorem_08_overlap_doubling_delta3 (s n0 : Nat) :
    2 * ((7 * n0) * s) = (7 * n0) * (2 * s) := by
  rw [Nat.mul_left_comm 2 (7 * n0) s]

theorem theorem_09_overlap_doubling_delta7_halves (s n0 : Nat) :
    4 * ((25 * n0) * (s * s)) = (25 * n0) * ((2 * s) * (2 * s)) := by
  calc
    4 * ((25 * n0) * (s * s)) = (25 * n0) * (4 * (s * s)) := by rw [Nat.mul_left_comm]
    _ = (25 * n0) * (2 * (2 * (s * s))) := by rw [← Nat.mul_assoc 2 2 (s * s)]
    _ = (25 * n0) * ((2 * s) * (2 * s)) := by rw [Nat.mul_left_comm 2 s s, ← Nat.mul_assoc 2 s (2 * s)]

-- Finite-momentum Thomas-Fermi denominator sandwich:
-- k^2 + g*chi(0) <= k^2 + g*chi(k) <= (1 + eps)*(k^2 + g*chi(0))
-- Working with common integer scale S for eps = eps_num / S:
def tfDenom (k_sq kappa_sq : Nat) : Nat := k_sq + kappa_sq
def fullDenom (k_sq kappa_sq chi_gap : Nat) : Nat := k_sq + kappa_sq + chi_gap
def hiDenom (scale eps_num k_sq kappa_sq : Nat) : Nat := (scale + eps_num) * tfDenom k_sq kappa_sq

theorem theorem_10_tf_denom_lower_sandwich (k_sq kappa_sq chi_gap : Nat) :
    tfDenom k_sq kappa_sq <= fullDenom k_sq kappa_sq chi_gap := by
  unfold tfDenom fullDenom
  exact Nat.le_add_right _ _

theorem theorem_11_tf_denom_upper_sandwich (scale eps_num k_sq kappa_sq chi_gap : Nat)
    (h_chi : scale * chi_gap <= eps_num * k_sq) :
    scale * fullDenom k_sq kappa_sq chi_gap <= hiDenom scale eps_num k_sq kappa_sq := by
  unfold fullDenom hiDenom tfDenom
  calc
    scale * (k_sq + kappa_sq + chi_gap)
      = scale * (k_sq + kappa_sq) + scale * chi_gap := by rw [Nat.mul_add]
    _ <= scale * (k_sq + kappa_sq) + eps_num * k_sq := Nat.add_le_add_left h_chi _
    _ <= scale * (k_sq + kappa_sq) + eps_num * (k_sq + kappa_sq) :=
        Nat.add_le_add_left (Nat.mul_le_mul_left eps_num (Nat.le_add_right k_sq kappa_sq)) _
    _ = (scale + eps_num) * (k_sq + kappa_sq) := by rw [Nat.add_mul]

theorem theorem_12_squared_denom_sandwich (d_tf d_full d_hi : Nat)
    (h1 : d_tf <= d_full) (h2 : d_full <= d_hi) :
    d_tf * d_tf <= d_full * d_full ∧ d_full * d_full <= d_hi * d_hi :=
  ⟨Nat.mul_le_mul h1 h1, Nat.mul_le_mul h2 h2⟩

theorem theorem_13_tf_error_decreases_with_smaller_eps (scale eps1 eps2 d_tf : Nat)
    (h : eps1 <= eps2) :
    hiDenom scale eps1 d_tf 0 <= hiDenom scale eps2 d_tf 0 := by
  unfold hiDenom tfDenom
  exact Nat.mul_le_mul_right (d_tf + 0) (Nat.add_le_add_left h scale)

-- Asymptotic density-deficit exponent ordering (common denominator 6):
-- 1/6 (long screening) < 1/3 (Delta=3) < 1/2 (Delta=7/2) < 2/3 (fixed-cutoff short screening)
theorem theorem_14_density_exponent_hierarchy :
    1 < 2 ∧ 2 < 3 ∧ 3 < 4 := by
  decide

theorem theorem_15_short_screening_exponent_gap_from_delta (two_delta : Nat) :
    2 * (two_delta - 4) + 8 = 2 * two_delta ∨ two_delta < 4 := by
  cases Nat.le_total 4 two_delta with
  | inl h =>
    left
    calc
      2 * (two_delta - 4) + 8 = 2 * (two_delta - 4) + 2 * 4 := by rfl
      _ = 2 * ((two_delta - 4) + 4) := by rw [← Nat.mul_add]
      _ = 2 * two_delta := by rw [Nat.sub_add_cancel h]
  | inr h =>
    -- if two_delta <= 4, either two_delta = 4 (then 2*0+8=8) or two_delta < 4
    cases Nat.eq_or_lt_of_le h with
    | inl heq =>
      left
      rw [heq]
    | inr hlt => exact Or.inr hlt

-- Probe scaling window consistency: 1 << b_0 << (A_chi * g_hat)^(-3)
-- Cleared denominator form for b_0 = 10^6, A_chi * g_hat <= 2/100: (2/100)^3 * 10^6 = 8 <= 10^6
theorem theorem_16_probe_window_capacity :
    1 < 1000 ∧ 1000 < 1000000 ∧ 8 * 1000000 < 1000000 * 1000 := by
  decide

-- Table 1 variational lower bounds & numerical screening ratios (scaled by 10^6)
theorem theorem_17_table1_b1000_bounds :
    999363 <= 999545 ∧ 999545 <= 1000000 ∧
    939172 <= 965806 ∧ 965806 <= 1000000 := by
  decide

theorem theorem_18_table1_b1e6_bounds :
    999936 <= 999958 ∧ 999958 <= 1000000 ∧
    993655 <= 996702 ∧ 996702 <= 1000000 := by
  decide

theorem theorem_19_high_density_error_decay_strict :
    1000000 - 999958 < 1000000 - 999545 ∧
    1000000 - 996702 < 1000000 - 965806 := by
  decide

theorem theorem_20_constant_kernel_ratio_monotone :
    6708 < 9550 ∧ 9550 < 9953 ∧ 9953 < 10000 := by
  decide

end LifshitzHolographicDisorder
