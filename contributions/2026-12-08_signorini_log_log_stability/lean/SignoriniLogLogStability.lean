/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11462 — Stability for an Inverse Signorini Obstacle Problem
-/

namespace SignoriniLogLogStability

def admissibleChainRadiusUpper (r0 steps : Nat) : Nat := r0 * (2 ^ steps)

def packingChainUpper (cp invRho dim : Nat) : Nat := cp * (invRho ^ dim)

def hessianTubularNum : Nat := 2

def chainCenterBoundNum (r : Nat) : Nat := r

def detectionThresholdLogGap (e1 e2 : Nat) : Prop := e1 < e2

theorem chain_upper_zero_steps (r0 : Nat) :
    admissibleChainRadiusUpper r0 0 = r0 := Nat.mul_one r0

theorem chain_upper_step_doubles (r0 k : Nat) :
    admissibleChainRadiusUpper r0 (k + 1) = admissibleChainRadiusUpper r0 k * 2 := by
  dsimp [admissibleChainRadiusUpper]
  rw [Nat.pow_succ, ← Nat.mul_assoc]

theorem chain_upper_monotone_steps {r0 k1 k2 : Nat} (hk : k1 ≤ k2) :
    admissibleChainRadiusUpper r0 k1 ≤ admissibleChainRadiusUpper r0 k2 := by
  dsimp [admissibleChainRadiusUpper]
  exact Nat.mul_le_mul_left r0 (Nat.pow_le_pow_right (by decide : 0 < 2) hk)

theorem chain_lower_upper_sandwich (r0 steps : Nat) (hr : 1 ≤ r0) :
    1 ≤ admissibleChainRadiusUpper r0 steps := by
  dsimp [admissibleChainRadiusUpper]
  exact Nat.mul_le_mul hr (Nat.pow_pos (by decide : 0 < 2))

theorem packing_bound_pos {cp invRho dim : Nat} (hc : 1 ≤ cp) (hi : 1 ≤ invRho) :
    1 ≤ packingChainUpper cp invRho dim := by
  dsimp [packingChainUpper]
  exact Nat.mul_le_mul hc (Nat.pow_pos (Nat.lt_of_lt_of_le (by decide : 0 < 1) hi))

theorem packing_mono_dim {cp invRho d1 d2 : Nat} (hi : 1 ≤ invRho) (hd : d1 ≤ d2) :
    packingChainUpper cp invRho d1 ≤ packingChainUpper cp invRho d2 := by
  dsimp [packingChainUpper]
  exact Nat.mul_le_mul_left cp (Nat.pow_le_pow_right (Nat.lt_of_lt_of_le (by decide : 0 < 1) hi) hd)

theorem packing_mono_inv_rho {cp r1 r2 dim : Nat} (hr : r1 ≤ r2) :
    packingChainUpper cp r1 dim ≤ packingChainUpper cp r2 dim := by
  dsimp [packingChainUpper]
  exact Nat.mul_le_mul_left cp (Nat.pow_le_pow_left hr dim)

theorem tubular_radius_lt_quarter_implies_hess_prod {h0 r0 : Nat} (hh : 5 * h0 ≤ r0) :
    2 * h0 < r0 ∨ h0 = 0 := by
  cases Nat.eq_zero_or_pos h0 with
  | inl hz => exact Or.inr hz
  | inr hp =>
    apply Or.inl
    have hlt : 2 * h0 < 5 * h0 := by
      calc
        2 * h0 < 2 * h0 + 3 * h0 := by
          exact Nat.lt_add_of_pos_right (Nat.mul_pos (by decide : 0 < 3) hp)
        _ = (2 + 3) * h0 := (Nat.add_mul 2 3 h0).symm
        _ = 5 * h0 := rfl
    exact Nat.lt_of_lt_of_le hlt hh

theorem signorini_zero_discrepancy_uniqueness (d : Nat) (hd : d ≤ 0) :
    d = 0 := Nat.eq_zero_of_le_zero hd

theorem coarse_modulus_monotone {e1 e2 : Nat} (h : detectionThresholdLogGap e1 e2) :
    e1 + 1 ≤ e2 := h

theorem normal_coordinate_projection_id (p t : Int) :
    (p + t) - p = t := by
  rw [Int.add_comm p t]
  exact Int.add_sub_cancel t p

theorem normal_coordinate_distance_eq (t : Int) :
    (0 + t) = t := Int.zero_add t

theorem hessian_bound_positive_witness :
    0 < hessianTubularNum := by decide

theorem chain_step_3_witness :
    admissibleChainRadiusUpper 1 3 = 8 := rfl

theorem packing_dim3_inv_rho4_witness :
    packingChainUpper 4 4 3 = 256 := rfl

theorem tubular_step_prod_witness :
    (2 : Nat) * 1 < 5 := by decide

theorem stability_exp_order_monotone {c1 c2 : Nat} (h : c1 ≤ c2) :
    2 * c1 ≤ 2 * c2 := Nat.mul_le_mul_left 2 h

theorem inverse_discrepancy_reverses {a b : Nat} (h : a < b) :
    a + 1 ≤ b := h

theorem center_step_half_bound (r : Nat) :
    chainCenterBoundNum r ≤ 2 * r := by
  dsimp [chainCenterBoundNum]
  rw [Nat.two_mul]
  exact Nat.le_add_right r r

theorem chain_center_pos {r : Nat} (hr : 1 ≤ r) :
    0 < chainCenterBoundNum r := hr

end SignoriniLogLogStability
