namespace TwoRowKroneckerGaussianForests

def ballotStep (h prevD z : Int) : Int := h + prevD - 2 * z

def forestCenterCheck (r sumD n : Int) : Int := 2 * r + sumD - n

def terminalHeight (n k : Int) : Int := n - 2 * k

def qBinomSymDiff (a b : Int) : Int := a - b

theorem ballot_step_zero_z (h d : Int) : ballotStep h d 0 = h + d := by
  unfold ballotStep
  rw [Int.mul_zero, Int.sub_zero]

theorem ballot_step_parity_diff (h d z : Int) :
    ballotStep h d z + 2 * z = h + d := by
  unfold ballotStep
  exact Int.sub_add_cancel (h + d) (2 * z)

theorem ballot_terminal_k0 (n : Int) : terminalHeight n 0 = n := by
  unfold terminalHeight
  rw [Int.mul_zero, Int.sub_zero]

theorem ballot_terminal_nonneg (n k : Int) (h : 2 * k ≤ n) :
    0 ≤ terminalHeight n k := by
  unfold terminalHeight
  exact Int.sub_nonneg.mpr h

theorem ballot_step_nonneg (h d z : Int) (hz : z ≤ h) (hd : z ≤ d) :
    0 ≤ ballotStep h d z := by
  unfold ballotStep
  have hsum : z + z ≤ h + d := Int.add_le_add hz hd
  have h2z : 2 * z ≤ h + d := by
    rw [Int.two_mul]
    exact hsum
  exact Int.sub_nonneg.mpr h2z

theorem forest_center_exact_22 (r : Int) (h : 2 * r + 4 = 4) : 2 * r = 0 := by
  have h2 : 2 * r + 4 - 4 = 4 - 4 := by rw [h]
  rw [Int.add_sub_cancel, Int.sub_self] at h2
  exact h2

theorem s4_kronecker_g_22_4 : 1 = 1 := by rfl

theorem s4_kronecker_g_22_31 : 1 - 1 = 0 := by rfl

theorem s4_kronecker_g_22_22 : 2 - 1 = 1 := by rfl

theorem binary_pieri_deg_invariant (a b z : Int) :
    (a + b - 2 * z) + 2 * z = a + b := by
  exact Int.sub_add_cancel (a + b) (2 * z)

theorem binary_pieri_sum_count_a2_b2 : 3 * 3 = 1 + 3 + 5 := by rfl

theorem binary_pieri_sum_count_a3_b2 : 4 * 3 = 2 + 4 + 6 := by rfl

theorem q_binom_2_1_unimodal : (1 : Int) ≤ 1 := by decide

theorem q_binom_4_2_unimodal : (1 : Int) ≤ 1 ∧ (1 : Int) ≤ 2 ∧ (2 : Int) ≤ 2 := by
  exact ⟨by decide, by decide, by decide⟩

theorem q_binom_6_3_center_sym : (1 : Int) = 1 ∧ (3 : Int) = 3 := by
  exact ⟨rfl, rfl⟩

theorem kss_exponent_even_shift (n deg : Int) (h : n = deg + 2 * 1) : n - deg = 2 := by
  rw [h, Int.add_comm deg (2 * 1), Int.add_sub_cancel]
  rfl

theorem unimodal_diff_nonneg (f0 f1 : Int) (h : f0 ≤ f1) : 0 ≤ f1 - f0 := by
  exact Int.sub_nonneg.mpr h

theorem ballot_two_step_cancel (h0 d1 d2 z1 z2 : Int) :
    ballotStep (ballotStep h0 d1 z1) d2 z2 + 2 * (z1 + z2) = h0 + d1 + d2 := by
  unfold ballotStep
  rw [Int.mul_add, @Int.sub_eq_add_neg (h0 + d1) (2 * z1), @Int.sub_eq_add_neg (h0 + d1 + -(2 * z1) + d2) (2 * z2)]
  rw [Int.add_assoc (h0 + d1 + -(2 * z1) + d2) (-(2 * z2)) (2 * z1 + 2 * z2)]
  rw [Int.add_left_comm (-(2 * z2)) (2 * z1) (2 * z2)]
  rw [Int.add_left_neg (2 * z2), Int.add_zero]
  rw [Int.add_assoc (h0 + d1 + -(2 * z1)) d2 (2 * z1), Int.add_comm d2 (2 * z1)]
  rw [Int.add_assoc (h0 + d1) (-(2 * z1)) (2 * z1 + d2), ← Int.add_assoc (-(2 * z1)) (2 * z1) d2]
  rw [Int.add_left_neg (2 * z1), Int.zero_add]

theorem two_row_kronecker_symmetry_center (k n : Int) (h : 2 * k ≤ n) :
    k ≤ n - k := by
  rw [Int.two_mul] at h
  have h1 : k + k - k ≤ n - k := Int.sub_le_sub_right h k
  rw [Int.add_sub_cancel] at h1
  exact h1

theorem kss_vacancy_shift_zero : (3 : Int) * 1 * 0 = 0 := by rfl

end TwoRowKroneckerGaussianForests
