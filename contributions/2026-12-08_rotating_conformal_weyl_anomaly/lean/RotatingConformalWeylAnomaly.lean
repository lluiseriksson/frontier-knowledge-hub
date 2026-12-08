namespace RotatingConformalWeylAnomaly

/-- Causal radial factor `1 - w^2` for boundary angular velocity `w`. -/
def causalFactor (s w : Int) : Int := s * s - w * w

/-- Rotating Weyl anomaly numerator factor `aBeta * (x1 - x2)^2`. -/
def weylShiftNum (aBeta x1 x2 : Int) : Int := aBeta * ((x1 - x2) * (x1 - x2))

/-- Squashed metric angular combination `1 + (lam - 1) * (cSq + sSq)`. -/
def squashFactor (lam sSq cSq : Int) : Int := 1 + (lam - 1) * (sSq + cSq)

private theorem sq_nonneg (a : Int) : 0 <= a * a := by
  by_cases ha : 0 <= a
  · exact Int.mul_nonneg ha ha
  · have hneg : 0 <= -a := by
      have t := Int.neg_le_neg (Int.le_of_lt (Int.not_le.mp ha))
      rw [Int.neg_zero] at t
      exact t
    have hm : 0 <= (-a) * (-a) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem causalFactor_split (s w : Int) :
    causalFactor s w = (s + w) * (s - w) := by
  dsimp [causalFactor]
  rw [Int.mul_sub, Int.add_mul, Int.add_mul, Int.mul_comm w s]
  rw [Int.sub_eq_add_neg (a := s * s + s * w) (b := s * w + w * w)]
  rw [Int.neg_add, Int.add_assoc (s * s) (s * w) (-(s * w) + -(w * w))]
  rw [← Int.add_assoc (s * w) (-(s * w)) (-(w * w)), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg]

theorem causalFactor_even (s w : Int) :
    causalFactor s (-w) = causalFactor s w := by
  dsimp [causalFactor]
  rw [Int.neg_mul_neg]

theorem causalFactor_pos {s w : Int} (h1 : w < s) (h2 : -s < w) :
    0 < causalFactor s w := by
  rw [causalFactor_split s w]
  have hp : 0 < s + w := by
    have ha := Int.add_lt_add_left h2 s
    rw [Int.add_right_neg] at ha
    exact ha
  exact Int.mul_pos hp (Int.sub_pos.mpr h1)

theorem weylShiftNum_nonneg {aBeta : Int} (ha : 0 <= aBeta) (x1 x2 : Int) :
    0 <= weylShiftNum aBeta x1 x2 :=
  Int.mul_nonneg ha (sq_nonneg (x1 - x2))

theorem weylShiftNum_symm (aBeta x1 x2 : Int) :
    weylShiftNum aBeta x1 x2 = weylShiftNum aBeta x2 x1 := by
  dsimp [weylShiftNum]
  have hid : (x2 - x1) * (x2 - x1) = (x1 - x2) * (x1 - x2) := by
    have hn : x2 - x1 = -(x1 - x2) := by
      rw [Int.sub_eq_add_neg (a := x1) (b := x2), Int.neg_add (a := x1) (b := -x2), Int.neg_neg]
      rw [Int.add_comm (-x1) x2, ← Int.sub_eq_add_neg]
    rw [hn, Int.neg_mul_neg]
  rw [hid]

theorem weylShiftNum_isotropic_zero (aBeta x : Int) :
    weylShiftNum aBeta x x = 0 := by
  dsimp [weylShiftNum]
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem squashFactor_unit_circle (lam : Int) :
    squashFactor lam 1 0 = lam := by
  dsimp [squashFactor]
  rw [Int.mul_one, Int.add_comm 1 (lam - 1), Int.sub_add_cancel]

theorem squashFactor_comm (lam sSq cSq : Int) :
    squashFactor lam sSq cSq = squashFactor lam cSq sSq := by
  dsimp [squashFactor]
  rw [Int.add_comm sSq cSq]

theorem causal_denom_product_pos {x1 x2 : Int} (h1 : 0 < x1) (h2 : 0 < x2) :
    0 < x1 * x2 := Int.mul_pos h1 h2

theorem static_ads_causal_unit (s : Int) : causalFactor s 0 = s * s := by
  dsimp [causalFactor]
  exact Int.sub_zero (s * s)

theorem anomaly_prefactor_twelve_pos : (0 : Nat) < 12 := by decide

theorem boundary_dim_four : (3 : Nat) + 1 = 4 := rfl

theorem conformal_charge_nonneg {c0 : Int} (hc : 0 <= c0) : 0 <= c0 := hc

theorem kerr_two_spins_comm (w1 w2 : Int) : w1 + w2 = w2 + w1 := Int.add_comm w1 w2

theorem expansion_deg_nonneg (q : Nat) : 0 <= 2 * q := Nat.zero_le (2 * q)

theorem inverse_temp_cube_pos {betaT : Int} (hb : 0 < betaT) :
    0 < betaT * (betaT * betaT) := Int.mul_pos hb (Int.mul_pos hb hb)

theorem rotation_twist_period_pos {beta : Int} (hb : 0 < beta) : 0 < beta := hb

theorem anomaly_vanishes_flat_boundary : weylShiftNum 1 1 1 = 0 := rfl

theorem odd_power_parity (q : Nat) : (2 * q) % 2 = 0 := Nat.mul_mod_right 2 q

theorem gravitational_action_denom_pos : (0 : Nat) < 16 := by decide

end RotatingConformalWeylAnomaly
