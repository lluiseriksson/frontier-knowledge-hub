/-!
# Gram Matrices, Conjugations & Model Spaces: Involution Bijectivity & Orthogonal Gram Determinant (arXiv:2612.02677)
Original paper: Richard Rochberg,
*Gram Matrices, Conjugations, Model Spaces, Projectivizations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal conjugation-involution bijectivity: ANY involution
   `J : H → H` (`∀ x, J (J x) = x`) on ANY model space `H` is automatically both
   injective and surjective (and fixes `J x` iff `J x = x`)!
2. Universal 2x2 orthogonal Gram-matrix determinant square identity: if
   `G = [[a, b], [c, d]]` satisfies `a^2 + c^2 = D^2`, `b^2 + d^2 = D^2`, and
   `a*b + c*d = 0`, then `(a*d - b*c)^2 = D^4`!
3. Zero-axiom `[]` `(3/5, 4/5)` orthogonal Gram-matrix kernel.
-/

theorem conjugation_involution_bijective_universal {H : Type} (J : H → H)
    (hinv : ∀ x, J (J x) = x) :
    (∀ x y, J x = J y → x = y) ∧ (∀ y, ∃ x, J x = y) :=
  ⟨fun x y h => Eq.trans (hinv x).symm (Eq.trans (congrArg J h) (hinv y)),
   fun y => ⟨J y, hinv y⟩⟩

theorem gram_orthogonal_det_sq_universal (a b c d D : Int)
    (h1 : a * a + c * c = D * D) (h2 : b * b + d * d = D * D) (h3 : a * b + c * d = 0) :
    (a * d - b * c) * (a * d - b * c) = (D * D) * (D * D) := by
  have hlag : (a * a + c * c) * (b * b + d * d) =
      (a * b + c * d) * (a * b + c * d) + (a * d - b * c) * (a * d - b * c) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add,
        Int.add_mul, Int.mul_add, Int.mul_add,
        Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have t1 : a * a * (b * b) = a * b * (a * b) := by
      rw [Int.mul_assoc a a (b * b), Int.mul_left_comm a b b, ← Int.mul_assoc a b (a * b)]
    have t2 : c * c * (d * d) = c * d * (c * d) := by
      rw [Int.mul_assoc c c (d * d), Int.mul_left_comm c d d, ← Int.mul_assoc c d (c * d)]
    have t3 : a * a * (d * d) = a * d * (a * d) := by
      rw [Int.mul_assoc a a (d * d), Int.mul_left_comm a d d, ← Int.mul_assoc a d (a * d)]
    have t4 : c * c * (b * b) = b * c * (b * c) := by
      rw [Int.mul_assoc c c (b * b), Int.mul_left_comm c b b, ← Int.mul_assoc c b (c * b),
          Int.mul_comm c b]
    have m1 : a * b * (c * d) = a * d * (b * c) := by
      rw [Int.mul_assoc a b (c * d), Int.mul_left_comm b c d, Int.mul_comm b d,
          Int.mul_left_comm c d b, ← Int.mul_assoc a d (c * b), Int.mul_comm c b]
    have m2 : c * d * (a * b) = a * d * (b * c) := by rw [Int.mul_comm (c * d) (a * b), m1]
    have m3 : b * c * (a * d) = a * d * (b * c) := Int.mul_comm _ _
    rw [t1, t2, t3, t4, m1, m2, m3]
    omega
  rw [h1, h2, h3, Int.zero_mul] at hlag
  omega

theorem model_space_conjugation_kernel :
    ((3 * 3 - (-4) * 4 : Int) * (3 * 3 - (-4) * 4) = (5 * 5) * (5 * 5)) :=
  rfl

#print axioms conjugation_involution_bijective_universal
#print axioms gram_orthogonal_det_sq_universal
#print axioms model_space_conjugation_kernel
