namespace SpheroidOpticalTumblingTorque

def dampingDiscNum (c1Sq twoM0I1 : Int) : Int := c1Sq - 4 * twoM0I1
def torquePeak (m0 rho : Int) : Int := m0 + rho
def torqueTrough (m0 rho : Int) : Int := m0 - rho
def powerRate (b omega : Int) : Int := -(b * (omega * omega))
def mechEnergyNum (omegaSq potNum : Int) : Int := omegaSq + 2 * potNum

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

private theorem two_mul_eq (a : Int) : 2 * a = a + a := by
  have h : (2 : Int) = 1 + 1 := by decide
  rw [h, Int.add_mul, Int.one_mul]

theorem thm01_power_nonpos (hb : 0 ≤ b) (omega : Int) :
    powerRate b omega ≤ 0 := by
  dsimp [powerRate]
  have hp : 0 ≤ b * (omega * omega) := Int.mul_nonneg hb (sq_nonneg omega)
  have hn := Int.neg_le_neg hp
  rw [Int.neg_zero] at hn
  exact hn

theorem thm02_power_strict_neg (hb : 0 < b) (ho : omega ≠ 0) :
    powerRate b omega < 0 := by
  dsimp [powerRate]
  have hsq : 0 < omega * omega := by
    cases Int.lt_trichotomy omega 0 with
    | inl hn =>
      have hp : 0 < -omega := Int.neg_pos.mpr hn
      have hm := Int.mul_pos hp hp
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
    | inr hr =>
      cases hr with
      | inl hz => exact False.elim (ho hz)
      | inr hp => exact Int.mul_pos hp hp
  have hp := Int.mul_pos hb hsq
  have hn := Int.neg_lt_neg hp
  rw [Int.neg_zero] at hn
  exact hn

theorem thm03_power_zero_at_equil (b : Int) :
    powerRate b 0 = 0 := by
  dsimp [powerRate]
  rw [Int.mul_zero]
  decide

theorem thm04_torque_peak_trough_sum (m0 rho : Int) :
    torquePeak m0 rho + torqueTrough m0 rho = 2 * m0 := by
  dsimp [torquePeak, torqueTrough]
  have s1 : m0 - rho = m0 + -rho := Int.sub_eq_add_neg
  rw [s1, swap4 m0 rho m0 (-rho), Int.add_right_neg, Int.add_zero, two_mul_eq m0]

theorem thm05_torque_peak_trough_diff (m0 rho : Int) :
    torquePeak m0 rho - torqueTrough m0 rho = 2 * rho := by
  dsimp [torquePeak, torqueTrough]
  have s1 : (m0 + rho) - (m0 - rho) = (m0 + rho) + -(m0 - rho) := Int.sub_eq_add_neg
  have s2 : m0 - rho = m0 + -rho := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.neg_neg, swap4 m0 rho (-m0) rho, Int.add_right_neg, Int.zero_add, two_mul_eq rho]

theorem thm06_torque_trough_pos (hr : rho < m0) :
    0 < torqueTrough m0 rho := by
  dsimp [torqueTrough]
  exact Int.sub_pos.mpr hr

theorem thm07_torque_peak_gt_trough (hr : 0 < rho) (m0 : Int) :
    torqueTrough m0 rho < torquePeak m0 rho := by
  dsimp [torquePeak, torqueTrough]
  have h0 := Int.add_lt_add_left hr (m0 - rho)
  rw [Int.add_zero] at h0
  have hn : 0 < 2 * rho := Int.mul_pos (by decide : (0 : Int) < 2) hr
  have h1 := Int.add_lt_add_left hn (m0 - rho)
  rw [Int.add_zero, two_mul_eq rho] at h1
  have s1 : m0 - rho = m0 + -rho := Int.sub_eq_add_neg
  rw [s1, Int.add_assoc m0 (-rho) (rho + rho), ← Int.add_assoc (-rho) rho rho,
      Int.add_left_neg, Int.zero_add] at h1
  exact h1

theorem thm08_critical_damping_zero (twoM0I1 : Int) :
    dampingDiscNum (4 * twoM0I1) twoM0I1 = 0 := by
  dsimp [dampingDiscNum]
  exact Int.sub_self (4 * twoM0I1)

theorem thm09_overdamped_pos (h : 4 * twoM0I1 < c1Sq) :
    0 < dampingDiscNum c1Sq twoM0I1 := by
  dsimp [dampingDiscNum]
  exact Int.sub_pos.mpr h

theorem thm10_underdamped_neg (h : c1Sq < 4 * twoM0I1) :
    dampingDiscNum c1Sq twoM0I1 < 0 := by
  dsimp [dampingDiscNum]
  have hp : 0 < 4 * twoM0I1 - c1Sq := Int.sub_pos.mpr h
  have hn := Int.neg_lt_neg hp
  rw [Int.neg_zero] at hn
  have s1 : 4 * twoM0I1 - c1Sq = 4 * twoM0I1 + -c1Sq := Int.sub_eq_add_neg
  have s2 : c1Sq - 4 * twoM0I1 = c1Sq + -(4 * twoM0I1) := Int.sub_eq_add_neg
  rw [s1, Int.neg_add, Int.neg_neg, Int.add_comm (-(4 * twoM0I1)) c1Sq, ← s2] at hn
  exact hn

theorem thm11_damping_disc_monotone_c1 (h : c1 ≤ c2) (d : Int) :
    dampingDiscNum c1 d ≤ dampingDiscNum c2 d := by
  dsimp [dampingDiscNum]
  exact Int.sub_le_sub_right h (4 * d)

theorem thm12_damping_disc_antitone_inertia (h : d1 ≤ d2) (c : Int) :
    dampingDiscNum c d2 ≤ dampingDiscNum c d1 := by
  dsimp [dampingDiscNum]
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) ≤ 4)) c

theorem thm13_mech_energy_nonneg (omega : Int) (hp : 0 ≤ potNum) :
    0 ≤ mechEnergyNum (omega * omega) potNum := by
  dsimp [mechEnergyNum]
  exact Int.add_nonneg (sq_nonneg omega) (Int.mul_nonneg (by decide : (0 : Int) ≤ 2) hp)

theorem thm14_mech_energy_strict_pos_kinetic (ho : omega ≠ 0) (hp : 0 ≤ potNum) :
    0 < mechEnergyNum (omega * omega) potNum := by
  dsimp [mechEnergyNum]
  have hk : 0 < omega * omega := by
    cases Int.lt_trichotomy omega 0 with
    | inl hn =>
      have hp0 : 0 < -omega := Int.neg_pos.mpr hn
      have hm := Int.mul_pos hp0 hp0
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
    | inr hr =>
      cases hr with
      | inl hz => exact False.elim (ho hz)
      | inr hp0 => exact Int.mul_pos hp0 hp0
  have hv : 0 ≤ 2 * potNum := Int.mul_nonneg (by decide : (0 : Int) ≤ 2) hp
  have hs := Int.add_lt_add_right hk (2 * potNum)
  rw [Int.zero_add] at hs
  have hv2 : 2 * potNum ≤ omega * omega + 2 * potNum := by
    have ha := Int.add_le_add_right (Int.le_of_lt hk) (2 * potNum)
    rw [Int.zero_add] at ha
    exact ha
  have _ := hv2
  have ha2 := Int.add_le_add_left hv (omega * omega)
  rw [Int.add_zero] at ha2
  exact Int.lt_of_lt_of_le hk ha2

theorem thm15_damping_inertia_factor_pos (m0 i1 : Int) (hm : 0 < m0) (hi : 0 < i1) :
    0 < 2 * m0 * i1 := by
  exact Int.mul_pos (Int.mul_pos (by decide : (0 : Int) < 2) hm) hi

theorem thm16_critical_eight_prod (m0 i1 : Int) :
    4 * (2 * m0 * i1) = 8 * (m0 * i1) := by
  have h42 : (4 : Int) * 2 = 8 := by decide
  rw [← Int.mul_assoc 4 (2 * m0) i1, ← Int.mul_assoc 4 2 m0, h42, Int.mul_assoc 8 m0 i1]

theorem thm17_torque_period_angle_scale (m0 i1 k : Int) :
    2 * (k * m0) * (k * i1) = (k * k) * (2 * m0 * i1) := by
  have mul4 : ∀ a b c d : Int, (a * b) * (c * d) = (a * c) * (b * d) := by
    intro a b c d
    rw [Int.mul_assoc a b (c * d), ← Int.mul_assoc b c d, Int.mul_comm b c,
        Int.mul_assoc c b d, ← Int.mul_assoc a c (b * d)]
  rw [← Int.mul_assoc 2 k m0, Int.mul_comm 2 k, Int.mul_assoc k 2 m0, mul4 k (2 * m0) k i1]

theorem thm18_power_even_in_omega (b omega : Int) :
    powerRate b (-omega) = powerRate b omega := by
  dsimp [powerRate]
  have hn : (-omega) * (-omega) = omega * omega := by
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hn]

theorem thm19_power_monotone_in_b (hb : b1 ≤ b2) (omega : Int) :
    powerRate b2 omega ≤ powerRate b1 omega := by
  dsimp [powerRate]
  exact Int.neg_le_neg (Int.mul_le_mul_of_nonneg_right hb (sq_nonneg omega))

theorem thm20_energy_drop_monotone (e0 dE : Int) (hd : dE ≤ 0) :
    e0 + dE ≤ e0 := by
  have ha := Int.add_le_add_left hd e0
  rw [Int.add_zero] at ha
  exact ha

end SpheroidOpticalTumblingTorque
