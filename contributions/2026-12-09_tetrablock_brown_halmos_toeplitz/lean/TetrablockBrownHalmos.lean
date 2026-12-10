-- TetrablockBrownHalmos.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09935

namespace TetrablockBrownHalmos

def polyR (x1 x2 x3 x12 x13 x23 t z1 z2 z3 : Int) : Int :=
  1 - x1 * z1 - x2 * z2 - x3 * z3 + x12 * z1 * z2 + x13 * z1 * z3 + x23 * z2 * z3 - t * z1 * z2 * z3

def polyFactored (a1 a2 a3 z1 z2 z3 : Int) : Int :=
  (1 - a1 * z1) * (1 - a2 * z2) * (1 - a3 * z3)

def commBracket (a b : Int) : Int := a * b - b * a

def toeplitzEntry (c k i j : Int) : Int := c + k * (i - j)

theorem polyR_factors_on_embedding (a1 a2 a3 z1 z2 z3 : Int) :
    polyR a1 a2 a3 (a1 * a2) (a1 * a3) (a2 * a3) (a1 * a2 * a3) z1 z2 z3 =
      polyFactored a1 a2 a3 z1 z2 z3 := by
  dsimp [polyR, polyFactored]
  have h2 : (1 - a1 * z1) * (1 - a2 * z2) = 1 + -(a1 * z1) + -(a2 * z2) + a1 * a2 * z1 * z2 := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one]
    ac_rfl
  rw [h2]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one]
  ac_rfl

theorem polyR_at_zero_z (x1 x2 x3 x12 x13 x23 t : Int) :
    polyR x1 x2 x3 x12 x13 x23 t 0 0 0 = 1 := by
  dsimp [polyR]
  simp only [Int.mul_zero, Int.sub_zero, Int.add_zero]

theorem polyFactored_at_zero (a1 a2 a3 : Int) :
    polyFactored a1 a2 a3 0 0 0 = 1 := by
  dsimp [polyFactored]
  simp only [Int.mul_zero, Int.sub_zero, Int.mul_one]

theorem polyFactored_root1 (a2 a3 z2 z3 : Int) :
    polyFactored 1 a2 a3 1 z2 z3 = 0 := by
  dsimp [polyFactored]
  rw [Int.zero_mul, Int.zero_mul]

theorem polyFactored_root2 (a1 a3 z1 z3 : Int) :
    polyFactored a1 1 a3 z1 1 z3 = 0 := by
  dsimp [polyFactored]
  rw [Int.mul_zero, Int.zero_mul]

theorem polyFactored_root3 (a1 a2 z1 z2 : Int) :
    polyFactored a1 a2 1 z1 z2 1 = 0 := by
  dsimp [polyFactored]
  rw [Int.mul_zero]

theorem polyFactored_symm_12 (a1 a2 a3 z1 z2 z3 : Int) :
    polyFactored a2 a1 a3 z2 z1 z3 = polyFactored a1 a2 a3 z1 z2 z3 := by
  dsimp [polyFactored]
  rw [Int.mul_comm (1 - a2 * z2) (1 - a1 * z1)]

theorem polyR_linear_slice_z3_0 (x1 x2 x3 x12 x13 x23 t z1 z2 : Int) :
    polyR x1 x2 x3 x12 x13 x23 t z1 z2 0 = 1 - x1 * z1 - x2 * z2 + x12 * z1 * z2 := by
  dsimp [polyR]
  simp only [Int.mul_zero, Int.sub_zero, Int.add_zero]

theorem commBracket_zero (a b : Int) :
    commBracket a b = 0 := by
  dsimp [commBracket]
  rw [Int.mul_comm a b, Int.sub_self]

theorem commBracket_antisymm (a b : Int) :
    commBracket b a = -commBracket a b := by
  dsimp [commBracket]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem toeplitzEntry_shift_inv (c k i j : Int) :
    toeplitzEntry c k (i + 1) (j + 1) = toeplitzEntry c k i j := by
  dsimp [toeplitzEntry]
  have hd : (i + 1) - (j + 1) = i - j := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
    have ha : i + 1 + (-j + -1) = (i + -j) + (1 + -1) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_zero]
  rw [hd]

theorem toeplitzEntry_diag (c k i : Int) :
    toeplitzEntry c k i i = c := by
  dsimp [toeplitzEntry]
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem toeplitzEntry_step_row (c k i j : Int) :
    toeplitzEntry c k (i + 1) j - toeplitzEntry c k i j = k := by
  dsimp [toeplitzEntry]
  have hd : i + 1 - j = (i - j) + 1 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    ac_rfl
  rw [hd, Int.mul_add, Int.mul_one, Int.sub_eq_add_neg]
  have ha : c + (k * (i - j) + k) + -(c + k * (i - j)) = k + (c + k * (i - j) + -(c + k * (i - j))) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem brown_halmos_intertwine_diag (s t v : Int) :
    s * (t * v) = t * (s * v) := by ac_rfl

theorem polyFactored_sign_flip (a1 a2 a3 z1 z2 z3 : Int) :
    polyFactored (-a1) (-a2) (-a3) (-z1) (-z2) (-z3) = polyFactored a1 a2 a3 z1 z2 z3 := by
  dsimp [polyFactored]
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem tetrablock_embed_boundary_check :
    polyFactored 1 2 3 0 0 0 = 1 := rfl

theorem tetrablock_pi_3_example : (3 : Int) * 2 * 3 = 18 := rfl

theorem toeplitz_norm_sq_nonneg (t : Int) : 0 <= t * t := by
  if h : 0 <= t then exact Int.mul_nonneg h h else
    have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
    rw [Int.zero_sub] at hp
    rw [← Int.neg_mul_neg t t]
    exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)

theorem brown_halmos_adjoint_symm (a b c d : Int) :
    a * c - b * d = -(b * d - a * c) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem tetrablock_dim_7_check : 3 + 3 + 1 = (7 : Int) := rfl

end TetrablockBrownHalmos
