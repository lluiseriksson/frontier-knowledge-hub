-- NullSurfaceGrSuperselection.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10036

namespace NullSurfaceGrSuperselection

def presymp4 (o2 o1 o01 o02 : Int) : Int := o2 + o1 + o01 + o02

def chargeVal (epsC piA dA xA c : Int) : Int := -(epsC * ((piA - dA) * xA + c))

def skew2 (u1 u2 v1 v2 : Int) : Int := u1 * v2 - u2 * v1

def shiftFlux (c f : Int) : Int := -(c * f)

theorem presymp4_gauge_rebalance (o2 o1 o01 o02 g : Int) :
    presymp4 (o2 + g) o1 (o01 - g) o02 = presymp4 o2 o1 o01 o02 := by
  dsimp [presymp4]
  rw [Int.sub_eq_add_neg]
  have ha : o2 + g + o1 + (o01 + -g) + o02 = o2 + o1 + o01 + o02 + (g + -g) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem presymp4_zero : presymp4 0 0 0 0 = 0 := rfl

theorem presymp4_additive (a2 a1 a01 a02 b2 b1 b01 b02 : Int) :
    presymp4 (a2 + b2) (a1 + b1) (a01 + b01) (a02 + b02) =
      presymp4 a2 a1 a01 a02 + presymp4 b2 b1 b01 b02 := by
  dsimp [presymp4]
  ac_rfl

theorem chargeVal_additive (epsC piA dA x1 c1 x2 c2 : Int) :
    chargeVal epsC piA dA (x1 + x2) (c1 + c2) =
      chargeVal epsC piA dA x1 c1 + chargeVal epsC piA dA x2 c2 := by
  dsimp [chargeVal]
  have ha : (piA - dA) * (x1 + x2) + (c1 + c2) =
      ((piA - dA) * x1 + c1) + ((piA - dA) * x2 + c2) := by
    rw [Int.mul_add]
    ac_rfl
  rw [ha, Int.mul_add, Int.neg_add]

theorem chargeVal_zero_area (piA dA xA c : Int) :
    chargeVal 0 piA dA xA c = 0 := by
  dsimp [chargeVal]
  rw [Int.zero_mul]
  rfl

theorem chargeVal_zero_generator (epsC piA dA : Int) :
    chargeVal epsC piA dA 0 0 = 0 := by
  dsimp [chargeVal]
  rw [Int.mul_zero, Int.add_zero, Int.mul_zero]
  rfl

theorem chargeVal_scale_eps (k epsC piA dA xA c : Int) :
    chargeVal (k * epsC) piA dA xA c = k * chargeVal epsC piA dA xA c := by
  dsimp [chargeVal]
  rw [Int.mul_assoc, Int.mul_neg]

theorem chargeVal_constraint_ker (epsC piA xA c : Int) :
    chargeVal epsC piA piA xA c = -(epsC * c) := by
  dsimp [chargeVal]
  rw [Int.sub_self, Int.zero_mul, Int.zero_add]

theorem skew2_antisymm (u1 u2 v1 v2 : Int) :
    skew2 u1 u2 v1 v2 = -skew2 v1 v2 u1 u2 := by
  dsimp [skew2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [Int.mul_comm u1 v2, Int.mul_comm u2 v1]

theorem skew2_self_zero (u1 u2 : Int) :
    skew2 u1 u2 u1 u2 = 0 := by
  dsimp [skew2]
  rw [Int.mul_comm u2 u1, Int.sub_self]

theorem skew2_bilinear_left (a1 a2 b1 b2 v1 v2 : Int) :
    skew2 (a1 + b1) (a2 + b2) v1 v2 = skew2 a1 a2 v1 v2 + skew2 b1 b2 v1 v2 := by
  dsimp [skew2]
  rw [Int.add_mul, Int.add_mul]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem skew2_scale_left (s u1 u2 v1 v2 : Int) :
    skew2 (s * u1) (s * u2) v1 v2 = s * skew2 u1 u2 v1 v2 := by
  dsimp [skew2]
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_sub]

theorem skew2_corner_shift_cancel (u1 u2 : Int) :
    skew2 u1 u2 u1 u2 + skew2 u2 u1 u2 u1 = 0 := by
  rw [skew2_self_zero, skew2_self_zero, Int.add_zero]

theorem shiftFlux_midpoint (f : Int) :
    2 * shiftFlux 1 f = shiftFlux 2 f := by
  dsimp [shiftFlux]
  rw [Int.one_mul, Int.mul_neg]

theorem shiftFlux_sum_ends (f : Int) :
    shiftFlux 0 f + shiftFlux 2 f = 2 * shiftFlux 1 f := by
  dsimp [shiftFlux]
  rw [Int.zero_mul, Int.one_mul, Int.mul_neg]
  have hz : (-0 : Int) = 0 := rfl
  rw [hz, Int.zero_add]

theorem shiftFlux_zero_c (f : Int) : shiftFlux 0 f = 0 := by
  dsimp [shiftFlux]
  rw [Int.zero_mul]
  rfl

theorem corner_torsor_action_assoc (g1 g2 g3 x : Int) :
    (x + g1 + g2) + g3 = x + (g1 + g2 + g3) := by
  ac_rfl

theorem corner_torsor_identity (x : Int) : x + 0 = x :=
  Int.add_zero x

theorem corner_torsor_inverse (x g : Int) : (x + g) + (-g) = x := by
  rw [Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem superselection_sector_invariant (q1 q2 d : Int) (hq : q1 = q2) :
    q1 + d = q2 + d := by
  rw [hq]

end NullSurfaceGrSuperselection
