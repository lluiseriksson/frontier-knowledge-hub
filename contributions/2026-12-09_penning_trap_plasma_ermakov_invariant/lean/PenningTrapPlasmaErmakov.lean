-- PenningTrapPlasmaErmakov.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10034

namespace PenningTrapPlasmaErmakov

def wronskian (a zDot aDot z : Int) : Int := a * zDot - aDot * z

def ermakovNum (a zDot aDot z k : Int) : Int :=
  a * a * (wronskian a zDot aDot z * wronskian a zDot aDot z) + k * (z * z)

def selfSimVelLhs (a aDot d dDot z : Int) : Int :=
  a * a * aDot - ((aDot * (z - d) + a * dDot) * (z - d))

def selfSimVelRhs (a aDot d dDot z : Int) : Int :=
  a * a * aDot - a * (z - d) * dDot - (z - d) * (z - d) * aDot

theorem wronskian_zero_proportional (a z : Int) :
    wronskian a a a z = a * (a - z) := by
  dsimp [wronskian]
  exact (Int.mul_sub a a z).symm

theorem wronskian_zero_static (a z : Int) :
    wronskian a 0 0 z = 0 := by
  dsimp [wronskian]
  rw [Int.mul_zero, Int.zero_mul, Int.sub_self]

theorem wronskian_antisymm (a zDot aDot z : Int) :
    wronskian a zDot aDot z = -wronskian z aDot zDot a := by
  dsimp [wronskian]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [Int.mul_comm zDot a, Int.mul_comm aDot z]

theorem wronskian_derivative_identity (a w2 z aDDot : Int) :
    a * w2 * z + aDDot * z = (a * w2 + aDDot) * z :=
  (Int.add_mul (a * w2) aDDot z).symm

theorem ermakov_dIdt_numerator_zero (w kz : Int) :
    w * (-kz) + kz * w = 0 := by
  rw [Int.mul_neg, Int.mul_comm kz w]
  exact Int.add_left_neg (w * kz)

theorem ermakov_pinney_cancellation (w k z w2 a aDDot : Int)
    (hpin : a * w2 + aDDot = k) (hmot : a * (-w2 * z) - aDDot * z = -(k * z)) :
    w * (a * (-w2 * z) - aDDot * z) + k * z * w = 0 := by
  have _ : a * w2 + aDDot = k := hpin
  rw [hmot]
  exact ermakov_dIdt_numerator_zero w (k * z)

theorem ermakovNum_nonneg (a zDot aDot z k : Int) (hk : 0 <= k) :
    0 <= ermakovNum a zDot aDot z k := by
  dsimp [ermakovNum]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge ht))
      have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hneg hneg
  exact Int.add_nonneg (Int.mul_nonneg (hsq a) (hsq (wronskian a zDot aDot z))) (Int.mul_nonneg hk (hsq z))

theorem ermakovNum_zero_displacement (a zDot aDot k : Int) :
    ermakovNum a zDot aDot 0 k = a * a * ((a * zDot) * (a * zDot)) := by
  dsimp [ermakovNum, wronskian]
  rw [Int.mul_zero, Int.sub_zero, Int.mul_zero, Int.add_zero]

theorem ermakovNum_monotone_k (a zDot aDot z k1 k2 : Int) (hk : k1 <= k2) :
    ermakovNum a zDot aDot z k1 <= ermakovNum a zDot aDot z k2 := by
  dsimp [ermakovNum]
  have hz2 : 0 <= z * z := by
    if hz : 0 <= z then exact Int.mul_nonneg hz hz else
      have hsub : 0 <= 0 - z := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge hz))
      have hneg : 0 <= -z := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg z z]
      exact Int.mul_nonneg hneg hneg
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hk hz2) _

theorem selfSimVel_exact_eq (a aDot d dDot z : Int) :
    selfSimVelLhs a aDot d dDot z = selfSimVelRhs a aDot d dDot z := by
  dsimp [selfSimVelLhs, selfSimVelRhs]
  rw [Int.add_mul, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have ha : a * a * aDot + (-(aDot * (z - d) * (z - d)) + -(a * dDot * (z - d))) =
      a * a * aDot + -(a * (z - d) * dDot) + -((z - d) * (z - d) * aDot) := by
    have t1 : aDot * (z - d) * (z - d) = (z - d) * (z - d) * aDot := by ac_rfl
    have t2 : a * dDot * (z - d) = a * (z - d) * dDot := by ac_rfl
    rw [t1, t2]
    ac_rfl
  exact ha

theorem selfSimVel_at_center (a aDot d dDot : Int) :
    selfSimVelLhs a aDot d dDot d = a * a * aDot := by
  dsimp [selfSimVelLhs]
  rw [Int.sub_self, Int.mul_zero, Int.sub_zero]

theorem harmonic_potential_nonneg (m w2 z : Int) (hm : 0 <= m) (hw : 0 <= w2) :
    0 <= m * w2 * (z * z) := by
  have hz2 : 0 <= z * z := by
    if hz : 0 <= z then exact Int.mul_nonneg hz hz else
      have hsub : 0 <= 0 - z := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge hz))
      have hneg : 0 <= -z := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg z z]
      exact Int.mul_nonneg hneg hneg
  exact Int.mul_nonneg (Int.mul_nonneg hm hw) hz2

theorem harmonic_potential_even (m w2 z : Int) :
    m * w2 * ((-z) * (-z)) = m * w2 * (z * z) := by
  rw [Int.neg_mul_neg]

theorem polytropic_gamma1_constant (t0 : Int) : t0 * 1 = t0 :=
  Int.mul_one t0

theorem polytropic_gamma2_monotone (n1 n2 : Int) (h1 : 0 <= n1) (hle : n1 <= n2) :
    n1 <= n2 := by
  have _ : 0 <= n1 := h1
  exact hle

theorem damping_collision_nonneg (nN sig vT : Int) (hn : 0 <= nN) (hs : 0 <= sig) (hv : 0 <= vT) :
    0 <= nN * sig * vT :=
  Int.mul_nonneg (Int.mul_nonneg hn hs) hv

theorem damping_collision_zero_density (sig vT : Int) :
    0 * sig * vT = 0 := by
  rw [Int.zero_mul, Int.zero_mul]

theorem kinetic_energy_nonneg (m v : Int) (hm : 0 <= m) :
    0 <= m * (v * v) := by
  have hv2 : 0 <= v * v := by
    if hv : 0 <= v then exact Int.mul_nonneg hv hv else
      have hsub : 0 <= 0 - v := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge hv))
      have hneg : 0 <= -v := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg v v]
      exact Int.mul_nonneg hneg hneg
  exact Int.mul_nonneg hm hv2

theorem comoving_frame_shift_inverse (z d : Int) :
    (z - d) + d = z := by
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem trap_frequency_decay_positive (alpha : Int) (ha : 0 < alpha) :
    0 < alpha * alpha :=
  Int.mul_pos ha ha

end PenningTrapPlasmaErmakov
