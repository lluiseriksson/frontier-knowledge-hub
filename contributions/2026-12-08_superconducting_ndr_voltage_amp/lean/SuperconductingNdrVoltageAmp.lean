namespace SuperconductingNdrVoltageAmp

/-- Integer stability margin `rAbs - rLoad` before onset of hysteresis. -/
def stabilityMargin (rAbs rLoad : Int) : Int := rAbs - rLoad

/-- Reconstructed scaled gap `2 * delta1 = vSum - vMatch`. -/
def gap1Double (vSum vMatch : Int) : Int := vSum - vMatch

/-- Reconstructed scaled gap `2 * delta2 = vSum + vMatch`. -/
def gap2Double (vSum vMatch : Int) : Int := vSum + vMatch

/-- Incremental tunnel voltage `dvIn - rLoad * diT`. -/
def deltaVT (dvIn rLoad diT : Int) : Int := dvIn - rLoad * diT

private theorem sq_nonneg (a : Int) : 0 <= a * a := by
  by_cases ha : 0 <= a
  · exact Int.mul_nonneg ha ha
  · have hneg : 0 <= -a := by
      have hlt : a < 0 := Int.not_le.mp ha
      have t := Int.neg_le_neg (Int.le_of_lt hlt)
      rw [Int.neg_zero] at t
      exact t
    have hm : 0 <= (-a) * (-a) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem stabilityMargin_pos {rAbs rLoad : Int} (h : rLoad < rAbs) :
    0 < stabilityMargin rAbs rLoad := Int.sub_pos.mpr h

theorem ndr_denom_eq_neg_margin (rAbs rLoad : Int) :
    (-rAbs) + rLoad = -(stabilityMargin rAbs rLoad) := by
  dsimp [stabilityMargin]
  rw [Int.sub_eq_add_neg, Int.neg_add (a := rAbs) (b := -rLoad), Int.neg_neg]

theorem ndr_gain_numerator_ge_denom {rAbs rLoad : Int}
    (_hr : rLoad < rAbs) (hl : 0 < rLoad) :
    stabilityMargin rAbs rLoad < rAbs := by
  dsimp [stabilityMargin]
  have h0 : -rLoad < 0 := Int.neg_neg_of_pos hl
  have h1 : rAbs + -rLoad < rAbs + 0 := Int.add_lt_add_left h0 rAbs
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at h1
  exact h1

theorem gap_sum_reconstruct (vSum vMatch : Int) :
    gap1Double vSum vMatch + gap2Double vSum vMatch = 2 * vSum := by
  dsimp [gap1Double, gap2Double]
  rw [Int.sub_eq_add_neg, Int.add_assoc vSum (-vMatch) (vSum + vMatch)]
  rw [Int.add_comm (-vMatch) (vSum + vMatch)]
  rw [Int.add_assoc vSum vMatch (-vMatch), Int.add_right_neg, Int.add_zero]
  exact (Int.two_mul vSum).symm

theorem gap_diff_reconstruct (vSum vMatch : Int) :
    gap2Double vSum vMatch - gap1Double vSum vMatch = 2 * vMatch := by
  dsimp [gap1Double, gap2Double]
  rw [Int.sub_eq_add_neg (a := vSum + vMatch) (b := vSum - vMatch)]
  rw [Int.sub_eq_add_neg (a := vSum) (b := vMatch), Int.neg_add (a := vSum) (b := -vMatch), Int.neg_neg]
  rw [Int.add_assoc vSum vMatch (-vSum + vMatch), Int.add_comm vMatch (-vSum + vMatch)]
  rw [Int.add_assoc (-vSum) vMatch vMatch, ← Int.two_mul vMatch]
  rw [← Int.add_assoc vSum (-vSum) (2 * vMatch), Int.add_right_neg, Int.zero_add]

theorem gap1_nonneg {vSum vMatch : Int} (h : vMatch <= vSum) :
    0 <= gap1Double vSum vMatch := Int.sub_nonneg.mpr h

theorem gap2_ordered {vSum vMatch : Int} (h : 0 <= vMatch) :
    gap1Double vSum vMatch <= gap2Double vSum vMatch := by
  dsimp [gap1Double, gap2Double]
  have hneg : -vMatch <= 0 := by
    have t := Int.neg_le_neg h
    rw [Int.neg_zero] at t
    exact t
  rw [Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.le_trans hneg h) vSum

theorem deltaVT_linear_add (dv1 dv2 rL di1 di2 : Int) :
    deltaVT (dv1 + dv2) rL (di1 + di2) = deltaVT dv1 rL di1 + deltaVT dv2 rL di2 := by
  dsimp [deltaVT]
  rw [Int.mul_add]
  rw [Int.sub_eq_add_neg (a := dv1 + dv2) (b := rL * di1 + rL * di2), Int.neg_add]
  rw [Int.add_assoc dv1 dv2 (-(rL * di1) + -(rL * di2)), Int.add_comm dv2 (-(rL * di1) + -(rL * di2))]
  rw [Int.add_assoc (-(rL * di1)) (-(rL * di2)) dv2]
  rw [← Int.add_assoc dv1 (-(rL * di1)) (-(rL * di2) + dv2)]
  rw [Int.add_comm (-(rL * di2)) dv2, ← Int.sub_eq_add_neg, ← Int.sub_eq_add_neg]

theorem deltaVT_neg_current_boost {dvIn rLoad diT : Int}
    (hr : 0 <= rLoad) (hdi : diT <= 0) :
    dvIn <= deltaVT dvIn rLoad diT := by
  dsimp [deltaVT]
  have hp : rLoad * diT <= 0 := Int.mul_nonpos_of_nonneg_of_nonpos hr hdi
  have hneg : 0 <= -(rLoad * diT) := by
    have t := Int.neg_le_neg hp
    rw [Int.neg_zero] at t
    exact t
  have ha : dvIn + 0 <= dvIn + -(rLoad * diT) := Int.add_le_add_left hneg dvIn
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem ndr_gain_amplifies_step {rAbs rLoad dv : Int}
    (_hr : rLoad < rAbs) (hl : 0 <= rLoad) (hdv : 0 <= dv) :
    (rAbs - rLoad) * dv <= rAbs * dv := by
  have hle : rAbs - rLoad <= rAbs := by
    have hneg : -rLoad <= 0 := by
      have t := Int.neg_le_neg hl
      rw [Int.neg_zero] at t
      exact t
    have ha := Int.add_le_add_left hneg rAbs
    rw [← Int.sub_eq_add_neg, Int.add_zero] at ha
    exact ha
  exact Int.mul_le_mul_of_nonneg_right hle hdv

theorem heater_half_power_sum (pH : Int) : pH + pH = 2 * pH := (Int.two_mul pH).symm

theorem heater_power_nonneg {iH vH : Int} (hi : 0 <= iH) (hv : 0 <= vH) :
    0 <= iH * vH := Int.mul_nonneg hi hv

theorem thd_harmonic_sq_nonneg (a : Int) : 0 <= a * a := sq_nonneg a

theorem thd_sum_four_harmonics_nonneg (a2 a3 a4 a5 : Int) :
    0 <= a2 * a2 + a3 * a3 + a4 * a4 + a5 * a5 := by
  have h23 : 0 <= a2 * a2 + a3 * a3 := Int.add_nonneg (sq_nonneg a2) (sq_nonneg a3)
  have h234 : 0 <= a2 * a2 + a3 * a3 + a4 * a4 := Int.add_nonneg h23 (sq_nonneg a4)
  exact Int.add_nonneg h234 (sq_nonneg a5)

theorem sinis_junction_symmetry_gap (d : Int) : gap1Double (2 * d) 0 = 2 * d := by
  dsimp [gap1Double]
  exact Int.sub_zero (2 * d)

theorem sinis_junction_equal_match (d : Int) : gap2Double (2 * d) 0 = 2 * d := by
  dsimp [gap2Double]
  exact Int.add_zero (2 * d)

theorem load_resistor_pos (rS rIn : Nat) (hs : 1 <= rS) : 0 < rS + rIn :=
  Nat.lt_of_lt_of_le hs (Nat.le_add_right rS rIn)

theorem harmonic_order_upper : (2 : Nat) <= 5 := by decide

theorem amplifier_unity_margin_zero (rAbs : Int) : stabilityMargin rAbs rAbs = 0 := by
  dsimp [stabilityMargin]
  exact Int.sub_self rAbs

theorem zero_input_zero_load_shift (rL : Int) : deltaVT 0 rL 0 = 0 := by
  dsimp [deltaVT]
  rw [Int.mul_zero, Int.sub_zero]

end SuperconductingNdrVoltageAmp
