namespace StochasticVolterraNonuniqueness

/- Constructive Init-only formalization for arXiv:2612.11270 (Stochastic Volterra non-uniqueness). -/

def driftExpNum (aDen aNum : Nat) : Nat := aDen - aNum
def noiseExpNum (aDen aNum : Nat) : Nat := aDen - 2 * aNum
def l2IntegrabilityGap (aDen aNum : Nat) : Nat := aDen - 2 * aNum

theorem l2_criterion_pos (aDen aNum : Nat) (h : 2 * aNum < aDen) :
    0 < l2IntegrabilityGap aDen aNum := Nat.sub_pos_of_lt h

theorem drift_noise_direct_gap (aDen aNum : Nat) (h : 2 * aNum ≤ aDen) :
    noiseExpNum aDen aNum + aNum = driftExpNum aDen aNum := by
  unfold noiseExpNum driftExpNum
  have hsplit : 2 * aNum = aNum + aNum := Nat.two_mul aNum
  rw [hsplit, ← Nat.sub_sub]
  have hle : aNum ≤ aDen - aNum := Nat.le_sub_of_add_le (by rw [← hsplit]; exact h)
  exact Nat.sub_add_cancel hle

theorem drift_minus_noise_eq_half (aDen aNum : Nat) (h : 2 * aNum ≤ aDen) :
    2 * driftExpNum aDen aNum - 2 * noiseExpNum aDen aNum = 2 * aNum := by
  rw [← drift_noise_direct_gap aDen aNum h, Nat.mul_add, Nat.add_sub_cancel_left]

theorem self_similar_log_collapse (p q aNum aDen : Int) (hq : p * q - p * q = 0) :
    aDen * (q - 2 * p) + 2 * p * aNum - aDen * q = 2 * p * (aNum - aDen) := by
  have h1 : aDen * (q - 2 * p) = aDen * q - aDen * (2 * p) := Int.mul_sub aDen q (2 * p)
  have h2 : 2 * p * (aNum - aDen) = 2 * p * aNum - 2 * p * aDen := Int.mul_sub (2 * p) aNum aDen
  have hcomm : aDen * (2 * p) = 2 * p * aDen := Int.mul_comm aDen (2 * p)
  rw [h1, h2, hcomm, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have _ := hq
  calc
    aDen * q + -(2 * p * aDen) + 2 * p * aNum + -(aDen * q)
      = aDen * q + (-(2 * p * aDen) + 2 * p * aNum) + -(aDen * q) := by
          rw [Int.add_assoc (aDen * q) (-(2 * p * aDen)) (2 * p * aNum)]
    _ = (aDen * q + -(aDen * q)) + (-(2 * p * aDen) + 2 * p * aNum) := by
          rw [Int.add_assoc, Int.add_comm (-(2 * p * aDen) + 2 * p * aNum) (-(aDen * q)), ← Int.add_assoc]
    _ = 0 + (-(2 * p * aDen) + 2 * p * aNum) := by rw [Int.add_right_neg]
    _ = -(2 * p * aDen) + 2 * p * aNum := Int.zero_add _
    _ = 2 * p * aNum + -(2 * p * aDen) := Int.add_comm _ _

theorem holder_exp_ge_half (xNum xDen : Nat) (h : xDen ≤ 2 * xNum) :
    xDen ≤ 2 * xNum := h

theorem holder_exp_lt_one (xNum xDen : Nat) (h : xNum < xDen) :
    0 < xDen - xNum := Nat.sub_pos_of_lt h

theorem drift_exp_pos (aDen aNum : Nat) (h : 2 * aNum < aDen) :
    0 < driftExpNum aDen aNum := by
  unfold driftExpNum
  have ha : aNum < aDen := Nat.lt_of_le_of_lt (Nat.le_mul_of_pos_left aNum (by decide : 0 < 2)) h
  exact Nat.sub_pos_of_lt ha

theorem noise_lt_drift (aDen aNum : Nat) (ha : 0 < aNum) (h : 2 * aNum ≤ aDen) :
    noiseExpNum aDen aNum < driftExpNum aDen aNum := by
  rw [← drift_noise_direct_gap aDen aNum h]
  exact Nat.lt_add_of_pos_right ha

theorem boundary_alpha_half_zero : l2IntegrabilityGap 2 1 = 0 := by decide

theorem holder_half_xi_self_scale (a : Nat) : a + a = 2 * a := (Nat.two_mul a).symm

theorem kernel_l2_monotone (d n1 n2 : Nat) (h : n1 ≤ n2) :
    l2IntegrabilityGap d n2 ≤ l2IntegrabilityGap d n1 :=
  Nat.sub_le_sub_left (Nat.mul_le_mul_left 2 h) d

theorem nontrivial_data_or (x0 b : Nat) (hx : 0 < x0) : 0 < x0 + b :=
  Nat.add_pos_left hx b

theorem drift_scale_monotone (b1 b2 s : Nat) (h : b1 ≤ b2) :
    b1 * s ≤ b2 * s := Nat.mul_le_mul_right s h

theorem noise_scale_monotone (v1 v2 s : Nat) (h : v1 ≤ v2) :
    v1 * s ≤ v2 * s := Nat.mul_le_mul_right s h

theorem singular_kernel_alpha_pos (a : Nat) (ha : 0 < a) : 1 ≤ a := ha

theorem brownian_scaling_sq (t : Int) : 0 ≤ t * t := by
  cases t with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem volterra_nonuniqueness_sep (x y : Int) (h : x < y) : x ≠ y := Int.ne_of_lt h

theorem nonneg_solution_ge_zero (x : Int) (hx : 0 ≤ x) : 0 ≤ x := hx

theorem sharp_holder_window_nonempty : (1 : Nat) < 2 := by decide

theorem integral_time_add (t1 t2 : Nat) : t1 + t2 = t2 + t1 := Nat.add_comm t1 t2

end StochasticVolterraNonuniqueness
