-- CholestericDirectorHelical.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09984

namespace CholestericDirectorHelical

def traceQ2 (z b : Int) : Int := (-z + b) + (-z - b) + 2 * z

def qDotCleared (z b c2 : Int) : Int :=
  (-z + b) * (-z + b * c2) + (-z - b) * (-z - b * c2) + 4 * z * z

def helicalTargetCleared (z b c2 : Int) : Int := 6 * z * z + 2 * b * b * c2

def directorNormSq (x y z : Int) : Int := x * x + y * y + z * z

def chiralTerm2 (b v s2 : Int) : Int := b * b * v * s2

theorem traceQ2_vanishes (z b : Int) :
    traceQ2 z b = 0 := by
  dsimp [traceQ2]
  rw [Int.sub_eq_add_neg]
  have h2z : 2 * z = z + z := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [h2, Int.add_mul, Int.one_mul]
  rw [h2z]
  have ha : -z + b + (-z + -b) + (z + z) = (-z + z) + (-z + z) + (b + -b) := by ac_rfl
  rw [ha, Int.add_left_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem traceQ_isotropic_zero : traceQ2 0 0 = 0 := rfl

theorem qDotCleared_eq_helicalTarget (z b c2 : Int) :
    qDotCleared z b c2 = helicalTargetCleared z b c2 := by
  dsimp [qDotCleared, helicalTargetCleared]
  have hL : (-z + b) * (-z + b * c2) = z * z + b * b * c2 + (-(z * (b * c2)) + -(b * z)) := by
    simp only [Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  have hR : (-z - b) * (-z - b * c2) = z * z + b * b * c2 + (z * (b * c2) + b * z) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [hL, hR]
  have ha : z * z + b * b * c2 + (-(z * (b * c2)) + -(b * z)) +
      (z * z + b * b * c2 + (z * (b * c2) + b * z)) + 4 * z * z =
      (z * z + z * z + 4 * z * z) + (b * b * c2 + b * b * c2) +
      (-(z * (b * c2)) + z * (b * c2)) + (-(b * z) + b * z) := by ac_rfl
  rw [ha, Int.add_left_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]
  have h6 : z * z + z * z + 4 * z * z = 6 * z * z := by
    rw [← Int.one_mul (z * z), Int.mul_assoc 4 z z, ← Int.add_mul, ← Int.add_mul]
    have c6 : (1 : Int) + 1 + 4 = 6 := rfl
    rw [c6, Int.mul_assoc]
  have h2b : b * b * c2 + b * b * c2 = 2 * b * b * c2 := by
    have h2 : 2 * b * b * c2 = b * b * c2 + b * b * c2 := by
      have c2v : (2 : Int) = 1 + 1 := rfl
      rw [c2v, Int.add_mul, Int.one_mul, Int.add_mul, Int.add_mul]
    exact h2.symm
  rw [h6, h2b]

theorem helicalTarget_uniaxial_limit (z c2 : Int) :
    helicalTargetCleared z 0 c2 = 6 * z * z := by
  dsimp [helicalTargetCleared]
  rw [Int.zero_mul, Int.add_zero]

theorem helicalTarget_planar_c2_one (z b : Int) :
    helicalTargetCleared z b 1 = 6 * z * z + 2 * b * b := by
  dsimp [helicalTargetCleared]
  rw [Int.mul_one]

theorem helicalTarget_antiferro_c2_neg (z b : Int) :
    helicalTargetCleared z b (-1) = 6 * z * z - 2 * b * b := by
  dsimp [helicalTargetCleared]
  rw [Int.mul_neg, Int.mul_one, Int.sub_eq_add_neg]

theorem helicalTarget_even_b (z b c2 : Int) :
    helicalTargetCleared z (-b) c2 = helicalTargetCleared z b c2 := by
  dsimp [helicalTargetCleared]
  have hb : (-b) * (-b) = b * b := Int.neg_mul_neg b b
  rw [Int.mul_assoc 2 (-b) (-b), hb, ← Int.mul_assoc 2 b b]

theorem helicalTarget_even_z (z b c2 : Int) :
    helicalTargetCleared (-z) b c2 = helicalTargetCleared z b c2 := by
  dsimp [helicalTargetCleared]
  have hz : (-z) * (-z) = z * z := Int.neg_mul_neg z z
  rw [Int.mul_assoc 6 (-z) (-z), hz, ← Int.mul_assoc 6 z z]

theorem helicalTarget_pitch_sum_zero (z b c2 : Int) :
    (helicalTargetCleared z b c2 - 6 * z * z) + (helicalTargetCleared z b (-c2) - 6 * z * z) = 0 := by
  dsimp [helicalTargetCleared]
  rw [Int.add_comm (6 * z * z) (2 * b * b * c2), Int.add_sub_cancel]
  rw [Int.add_comm (6 * z * z) (2 * b * b * (-c2)), Int.add_sub_cancel]
  rw [Int.mul_neg, Int.add_right_neg]

theorem chiralTerm2_vanishes_achiral (b s2 : Int) :
    chiralTerm2 b 0 s2 = 0 := by
  dsimp [chiralTerm2]
  rw [Int.mul_zero, Int.zero_mul]

theorem chiralTerm2_flip_sign (b v s2 : Int) :
    chiralTerm2 b (-v) s2 = -chiralTerm2 b v s2 := by
  dsimp [chiralTerm2]
  rw [Int.mul_neg, Int.neg_mul]

theorem chiralTerm2_flip_angle (b v s2 : Int) :
    chiralTerm2 b v (-s2) = -chiralTerm2 b v s2 := by
  dsimp [chiralTerm2]
  rw [Int.mul_neg]

theorem chiralTerm2_even_b (b v s2 : Int) :
    chiralTerm2 (-b) v s2 = chiralTerm2 b v s2 := by
  dsimp [chiralTerm2]
  rw [Int.neg_mul_neg]

theorem directorNormSq_nonneg (x y z : Int) :
    0 <= directorNormSq x y z := by
  dsimp [directorNormSq]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge ht))
      have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hneg hneg
  exact Int.add_nonneg (Int.add_nonneg (hsq x) (hsq y)) (hsq z)

theorem directorNormSq_even (x y z : Int) :
    directorNormSq (-x) (-y) (-z) = directorNormSq x y z := by
  dsimp [directorNormSq]
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem nematic_nem_z2_value : 9 * 4 = (36 : Int) := rfl

theorem tricritical_energy_cleared_z23 : (-9 : Int) * 1 - 9 * 4 / 2 = -27 := by decide

theorem helical_bond_pythagoras (b c2 s2 : Int) (h : c2 * c2 + s2 * s2 = 1) :
    (b * b * c2) * (b * b * c2) + (b * b * s2) * (b * b * s2) = (b * b) * (b * b) := by
  have hf : (b * b * c2) * (b * b * c2) + (b * b * s2) * (b * b * s2) =
      (b * b) * (b * b) * (c2 * c2 + s2 * s2) := by
    rw [Int.mul_add]
    ac_rfl
  rw [hf, h, Int.mul_one]

theorem qTensor_diag_sum_squares_nonneg (a c d : Int) :
    0 <= a * a + c * c + d * d :=
  directorNormSq_nonneg a c d

theorem chiral_bond_add_comm (x y : Int) : x + y = y + x :=
  Int.add_comm x y

end CholestericDirectorHelical
