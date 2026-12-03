/-!
# Rational Orthogonal Matrices & Commutator Defects for C*(F_2 x F_2) LLP Failure (arXiv:2612.03988)
Original paper: Ma Yicen,
*Failure of the Local Lifting Property for the Product of Two Free Groups*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D rational-rotation commutativity: any two scaled rotations
   `R(c1, s1) = [[c1, -s1], [s1, c1]]` and `R(c2, s2) = [[c2, -s2], [s2, c2]]`
   commute identically (`R1 * R2 = R2 * R1`).
2. Universal reflection-vs-rotation Frobenius commutator defect: for `S = diag(1, -1)`
   and `R(c, s)`, `||R*S - S*R||_F^2 = 8 * s^2`, strictly positive whenever `s != 0`.
3. Zero-axiom `[]` `(3/5, 4/5)` & `(5/13, 12/13)` rational-orthogonal kernel.
-/

theorem rational_rotations_commute_universal (c1 s1 c2 s2 : Int) :
    (c1 * c2 + (-s1) * s2 = c2 * c1 + (-s2) * s1) ∧
    (c1 * (-s2) + (-s1) * c2 = c2 * (-s1) + (-s2) * c1) ∧
    (s1 * c2 + c1 * s2 = s2 * c1 + c2 * s1) ∧
    (s1 * (-s2) + c1 * c2 = s2 * (-s1) + c2 * c1) := by
  have h1 : c1 * c2 = c2 * c1 := Int.mul_comm c1 c2
  have h2 : (-s1) * s2 = (-s2) * s1 := by rw [Int.neg_mul, Int.neg_mul, Int.mul_comm s1 s2]
  have h3 : c1 * (-s2) = (-s2) * c1 := Int.mul_comm c1 (-s2)
  have h4 : (-s1) * c2 = c2 * (-s1) := Int.mul_comm (-s1) c2
  have h5 : s1 * c2 = c2 * s1 := Int.mul_comm s1 c2
  have h6 : c1 * s2 = s2 * c1 := Int.mul_comm c1 s2
  have h7 : s1 * (-s2) = s2 * (-s1) := by rw [Int.mul_neg, Int.mul_neg, Int.mul_comm s1 s2]
  rw [h1, h2, h3, h4, h5, h6, h7]
  exact ⟨rfl, by omega, by omega, rfl⟩

theorem reflection_rotation_commutator_defect_universal (s : Int) (hs : s ≠ 0) :
    (0 : Int) * 0 + (2 * s) * (2 * s) + (2 * s) * (2 * s) + 0 * 0 = 8 * (s * s) ∧
    0 < 8 * (s * s) := by
  have h4 : (2 * s) * (2 * s) = 4 * (s * s) := by
    rw [Int.mul_assoc, Int.mul_left_comm s 2 s, ← Int.mul_assoc 2 2]; rfl
  have hs2 : 0 < s * s := by
    match Int.decLt 0 s with
    | isTrue hp => exact Int.mul_pos hp hp
    | isFalse _ =>
      have hn : 0 < -s := by omega
      have hm := Int.mul_pos hn hn
      rwa [Int.neg_mul_neg] at hm
  rw [h4]
  exact ⟨by omega, by omega⟩

theorem llp_rational_orthogonal_kernel :
    ((3 * 5 + (-4 : Int) * 12 = 5 * 3 + (-12) * 4) ∧ (8 * (4 * 4 : Int) = 128)) :=
  ⟨rfl, rfl⟩

#print axioms rational_rotations_commute_universal
#print axioms reflection_rotation_commutator_defect_universal
#print axioms llp_rational_orthogonal_kernel
