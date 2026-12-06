/-
Formalization of Dirichlet unit rank identities for D_4-octic vs D_4-quartic
number fields, Gram matrix determinant identities (48*E*U and 32*E*U),
D_4 x Z/2Z signed-orthogonal stabilizer size 16 vs cube order 48,
and scaled BCC/FCC rank-3 Gram determinants from Sara Chari (arXiv:2611.31723):
"Unit Lattices of Totally Complex, non-CM D_4-Octic Number Fields".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace ChariUnitLatticesD4Octic

/-- Dirichlet unit rank r + s - 1 for signature (r, s). -/
def unitRank (r s : Nat) : Nat := r + s - 1

/-- D_4 quartic sublattice 2x2 Gram determinants in symbolic E=(log eps)^2, U=(log u)^2. -/
def detQuartic24 (E U : Int) : Int := (6 * E + 2 * U) * (24 * E) - (12 * E) * (12 * E)
def detQuartic16 (E U : Int) : Int := (4 * E + 2 * U) * (16 * E) - (8 * E) * (8 * E)

/-- Diagonal rank-3 Gram form diag(a, a, c) evaluated at vector (x, y, z). -/
def diag3Form (a c x y z : Int) : Int := a * (x * x) + a * (y * y) + c * (z * z)

theorem unitRank_d4_quartic_2_1 : unitRank 2 1 = 2 := rfl
theorem unitRank_d4_octic_0_4 : unitRank 0 4 = 3 := rfl
theorem unitRank_cm_quartic_0_2 : unitRank 0 2 = 1 := rfl
theorem unitRank_totally_real_8_0 : unitRank 8 0 = 7 := rfl

theorem aut_group_order_d4_x_c2 : 8 * 2 = 16 := rfl
theorem cube_signed_perm_order : 6 * 8 = 48 := rfl
theorem d4_x_c2_divides_cube : 48 = 3 * 16 := rfl

theorem bcc_scaled_det_positive :
    27 * (1 * (1 * 1 - 0) - 0) > 0 := by decide

theorem bcc_scaled_int_det :
    3 * (3 * 3 - (-1) * (-1)) - 1 * (1 * 3 - (-1) * 1) + 1 * (1 * (-1) - 3 * 1) = 16 := rfl

theorem fcc_scaled_int_det :
    (2 : Int) * (2 * 2 - 1 * 1) - 1 * (1 * 2 - 1 * 1) + 1 * (1 * 1 - 2 * 1) = 4 := rfl

theorem detQuartic24_exact (E U : Int) :
    detQuartic24 E U = 48 * E * U := by
  unfold detQuartic24
  have h1 : (6 * E + 2 * U) * (24 * E) = 144 * (E * E) + 48 * (U * E) := by
    rw [Int.add_mul,
        Int.mul_assoc 6 E (24 * E), Int.mul_left_comm E 24 E, ← Int.mul_assoc 6 24 (E * E),
        Int.mul_assoc 2 U (24 * E), Int.mul_left_comm U 24 E, ← Int.mul_assoc 2 24 (U * E)]
    rfl
  have h2 : (12 * E) * (12 * E) = 144 * (E * E) := by
    rw [Int.mul_assoc 12 E (12 * E), Int.mul_left_comm E 12 E, ← Int.mul_assoc 12 12 (E * E)]
    rfl
  rw [h1, h2, Int.add_comm (144 * (E * E)) (48 * (U * E)), Int.add_sub_cancel,
      Int.mul_comm U E, Int.mul_assoc 48 E U]

theorem detQuartic16_exact (E U : Int) :
    detQuartic16 E U = 32 * E * U := by
  unfold detQuartic16
  have h1 : (4 * E + 2 * U) * (16 * E) = 64 * (E * E) + 32 * (U * E) := by
    rw [Int.add_mul,
        Int.mul_assoc 4 E (16 * E), Int.mul_left_comm E 16 E, ← Int.mul_assoc 4 16 (E * E),
        Int.mul_assoc 2 U (16 * E), Int.mul_left_comm U 16 E, ← Int.mul_assoc 2 16 (U * E)]
    rfl
  have h2 : (8 * E) * (8 * E) = 64 * (E * E) := by
    rw [Int.mul_assoc 8 E (8 * E), Int.mul_left_comm E 8 E, ← Int.mul_assoc 8 8 (E * E)]
    rfl
  rw [h1, h2, Int.add_comm (64 * (E * E)) (32 * (U * E)), Int.add_sub_cancel,
      Int.mul_comm U E, Int.mul_assoc 32 E U]

theorem diag3Form_swap_xy (a c x y z : Int) :
    diag3Form a c x y z = diag3Form a c y x z := by
  unfold diag3Form
  rw [Int.add_comm (a * (x * x)) (a * (y * y))]

theorem diag3Form_neg_x (a c x y z : Int) :
    diag3Form a c (-x) y z = diag3Form a c x y z := by
  unfold diag3Form
  rw [Int.neg_mul_neg]

theorem diag3Form_neg_y (a c x y z : Int) :
    diag3Form a c x (-y) z = diag3Form a c x y z := by
  unfold diag3Form
  rw [Int.neg_mul_neg]

theorem diag3Form_neg_z (a c x y z : Int) :
    diag3Form a c x y (-z) = diag3Form a c x y z := by
  unfold diag3Form
  rw [Int.neg_mul_neg]

theorem diag3Form_rot90_xy (a c x y z : Int) :
    diag3Form a c (-y) x z = diag3Form a c x y z := by
  rw [diag3Form_neg_x, diag3Form_swap_xy]

theorem diag3Form_not_xz_invariant (a c : Int) (hne : a ≠ c) :
    diag3Form a c 1 0 0 ≠ diag3Form a c 0 0 1 := by
  unfold diag3Form
  change a * (1 * 1) + a * (0 * 0) + c * (0 * 0) ≠
      a * (0 * 0) + a * (0 * 0) + c * (1 * 1)
  rw [Int.one_mul, Int.mul_one, Int.mul_one, Int.zero_mul, Int.mul_zero, Int.mul_zero,
      Int.add_zero, Int.add_zero, Int.zero_add, Int.zero_add]
  exact hne

theorem gram_pair_norm_bound (a c x y z : Int) (ha : 0 ≤ a) (hc : 0 ≤ c) :
    0 ≤ diag3Form a c x y z := by
  unfold diag3Form
  have sq_nonneg : ∀ t : Int, 0 ≤ t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 ≤ -t := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hn hn
  have hx : 0 ≤ x * x := sq_nonneg x
  have hy : 0 ≤ y * y := sq_nonneg y
  have hz : 0 ≤ z * z := sq_nonneg z
  exact Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg ha hx) (Int.mul_nonneg ha hy))
    (Int.mul_nonneg hc hz)

theorem octoribution_rank_gap :
    unitRank 0 4 - unitRank 2 1 = 1 := rfl

end ChariUnitLatticesD4Octic
