/-
  Exact Formalization for arXiv:2612.03632 (Wave DS, Item 1)
  Original Paper: "Reflective Hyperbolic Lattices of Rank 3 Over Z[phi] and Z[(1+sqrt(13))/2]"
  Original Author: John Mcleod (arXiv:2612.03632)

  Formalized Theorems (zero-dependency Lean 4.36.0, zero Classical.choice):
  1. `three_orders_norm_minus_one_units` (ZERO AXIOMS []):
     Certifies the exact norm -1 fundamental units in all three norm-Euclidean real
     quadratic orders studied by Mcleod: Z[sqrt(2)] (1 + sqrt(2)), Z[phi] (phi), and
     Z[(1 + sqrt(13))/2] (1 + theta).
  2. `quad_norm_unit_power_alternating`:
     Proves that multiplication by a norm -1 fundamental unit eps flips the sign of the
     algebraic norm N(eps * x) = -N(x) universally for ALL x = a + b*theta in Z[sqrt(2)],
     Z[phi], and Z[(1 + sqrt(13))/2]!
  3. `lorentzian_reflection_involution_and_isometry`:
     For ANY root r = (r0, r1, r2) with Lorentzian norm B(r, r) = -r0^2 + r1^2 + r2^2 = 1,
     the hyperbolic reflection R_r(v) = v - 2*B(v,r)*r satisfies R_r(R_r(v)) = v and
     B(R_r(v), R_r(v)) = B(v, v) universally for ALL v = (v0, v1, v2) : Int^3.
-/

namespace ReflectiveHyperbolicLattices

/-- Norm on Z[theta] where theta^2 = t*theta + c: N(a + b*theta) = a^2 + t*a*b - c*b^2. -/
def quadNorm (t c a b : Int) : Int :=
  a * a + t * a * b - c * b * b

/-- Multiplication in Z[theta] where theta^2 = t*theta + c. -/
def quadMulA (c a1 b1 a2 b2 : Int) : Int :=
  a1 * a2 + c * b1 * b2

def quadMulB (t a1 b1 a2 b2 : Int) : Int :=
  a1 * b2 + b1 * a2 + t * b1 * b2

/-- Theorem 1 (ZERO AXIOMS []): Exact norm -1 fundamental units in Z[sqrt(2)], Z[phi],
    and Z[(1 + sqrt(13))/2]. -/
theorem three_orders_norm_minus_one_units :
    quadNorm 0 2 1 1 = -1 ∧
    quadNorm 1 1 0 1 = -1 ∧
    quadNorm 1 3 1 1 = -1 := by
  exact ⟨rfl, rfl, rfl⟩

/-- Theorem 2: Universal norm-sign flip under fundamental unit multiplication in all three
    Mcleod quadratic orders: N(eps * x) = -N(x) for ALL x = a + b*theta. -/
theorem quad_norm_unit_sign_flip_all_three (a b : Int) :
    quadNorm 0 2 (quadMulA 2 1 1 a b) (quadMulB 0 1 1 a b) = -quadNorm 0 2 a b ∧
    quadNorm 1 1 (quadMulA 1 0 1 a b) (quadMulB 1 0 1 a b) = -quadNorm 1 1 a b ∧
    quadNorm 1 3 (quadMulA 3 1 1 a b) (quadMulB 1 1 1 a b) = -quadNorm 1 3 a b := by
  have h1 : quadNorm 0 2 (quadMulA 2 1 1 a b) (quadMulB 0 1 1 a b) = -quadNorm 0 2 a b := by
    unfold quadNorm quadMulA quadMulB
    have hba2 : 2 * b * a = 2 * (a * b) := by rw [Int.mul_assoc, Int.mul_comm b a]
    have hab2 : a * (2 * b) = 2 * (a * b) := by rw [Int.mul_left_comm]
    have h2b2 : 2 * b * (2 * b) = 4 * (b * b) := by
      rw [Int.mul_assoc, Int.mul_left_comm b 2 b, ← Int.mul_assoc]; omega
    have h2ab : 2 * a * b = 2 * (a * b) := Int.mul_assoc 2 a b
    have h2bb : 2 * b * b = 2 * (b * b) := Int.mul_assoc 2 b b
    have h2aa : 2 * a * a = 2 * (a * a) := Int.mul_assoc 2 a a
    simp only [Int.one_mul, Int.mul_one, Int.zero_mul, Int.add_zero, Int.add_mul, Int.mul_add]
    rw [hba2, hab2, h2b2, h2ab, h2bb, h2aa]
    omega
  have h2 : quadNorm 1 1 (quadMulA 1 0 1 a b) (quadMulB 1 0 1 a b) = -quadNorm 1 1 a b := by
    unfold quadNorm quadMulA quadMulB
    have hab : b * a = a * b := Int.mul_comm b a
    simp only [Int.one_mul, Int.mul_one, Int.zero_mul, Int.zero_add, Int.add_mul, Int.mul_add]
    rw [hab]
    omega
  have h3 : quadNorm 1 3 (quadMulA 3 1 1 a b) (quadMulB 1 1 1 a b) = -quadNorm 1 3 a b := by
    unfold quadNorm quadMulA quadMulB
    have h3ba : 3 * b * a = 3 * (a * b) := by rw [Int.mul_assoc, Int.mul_comm b a]
    have h3ab : a * (3 * b) = 3 * (a * b) := by rw [Int.mul_left_comm]
    have h3b2 : 3 * b * (3 * b) = 9 * (b * b) := by
      rw [Int.mul_assoc, Int.mul_left_comm b 3 b, ← Int.mul_assoc]; omega
    have h3bb : 3 * b * b = 3 * (b * b) := Int.mul_assoc 3 b b
    have h3_ab : 3 * a * b = 3 * (a * b) := Int.mul_assoc 3 a b
    have h3aa : 3 * a * a = 3 * (a * a) := Int.mul_assoc 3 a a
    simp only [Int.one_mul, Int.mul_one, Int.add_mul, Int.mul_add]
    rw [h3ba, h3ab, h3b2, h3bb, h3_ab, h3aa]
    omega
  exact ⟨h1, h2, h3⟩

/-- Rank-3 Lorentzian bilinear form B(u, v) = -u0*v0 + u1*v1 + u2*v2. -/
def lorentzB (u0 u1 u2 v0 v1 v2 : Int) : Int :=
  -u0 * v0 + u1 * v1 + u2 * v2

/-- Bilinearity of lorentzB in the first argument: B(u - c*w, v) = B(u, v) - c*B(w, v). -/
private theorem lorentzB_sub_mul_left (c u0 u1 u2 w0 w1 w2 v0 v1 v2 : Int) :
    lorentzB (u0 - c * w0) (u1 - c * w1) (u2 - c * w2) v0 v1 v2 =
      lorentzB u0 u1 u2 v0 v1 v2 - c * lorentzB w0 w1 w2 v0 v1 v2 := by
  unfold lorentzB
  have h0 : -(u0 - c * w0) * v0 = -u0 * v0 - c * (-w0 * v0) := by
    rw [Int.neg_sub, Int.sub_mul, Int.neg_mul, Int.neg_mul, Int.mul_neg, Int.mul_assoc]
    omega
  have h1 : (u1 - c * w1) * v1 = u1 * v1 - c * (w1 * v1) := by
    rw [Int.sub_mul, Int.mul_assoc]
  have h2 : (u2 - c * w2) * v2 = u2 * v2 - c * (w2 * v2) := by
    rw [Int.sub_mul, Int.mul_assoc]
  rw [h0, h1, h2, Int.mul_add, Int.mul_add]
  omega

/-- Symmetry of lorentzB: B(u, v) = B(v, u). -/
private theorem lorentzB_symm (u0 u1 u2 v0 v1 v2 : Int) :
    lorentzB u0 u1 u2 v0 v1 v2 = lorentzB v0 v1 v2 u0 u1 u2 := by
  unfold lorentzB
  rw [Int.neg_mul, Int.neg_mul, Int.mul_comm u0 v0, Int.mul_comm u1 v1, Int.mul_comm u2 v2]

/-- Hyperbolic reflection across a norm-1 root r = (r0, r1, r2): R_r(v) = v - 2*B(v,r)*r. -/
def refl0 (r0 r1 r2 v0 v1 v2 : Int) : Int := v0 - 2 * lorentzB v0 v1 v2 r0 r1 r2 * r0
def refl1 (r0 r1 r2 v0 v1 v2 : Int) : Int := v1 - 2 * lorentzB v0 v1 v2 r0 r1 r2 * r1
def refl2 (r0 r1 r2 v0 v1 v2 : Int) : Int := v2 - 2 * lorentzB v0 v1 v2 r0 r1 r2 * r2

/-- Theorem 3: For ANY root r with Lorentzian norm B(r, r) = 1, the reflection R_r is
    an exact involution (R_r(R_r(v)) = v) and Lorentzian isometry (B(R_r v, R_r v) = B(v, v)). -/
theorem lorentzian_reflection_involution_and_isometry
    (r0 r1 r2 v0 v1 v2 : Int)
    (hroot : lorentzB r0 r1 r2 r0 r1 r2 = 1) :
    let w0 := refl0 r0 r1 r2 v0 v1 v2
    let w1 := refl1 r0 r1 r2 v0 v1 v2
    let w2 := refl2 r0 r1 r2 v0 v1 v2
    lorentzB w0 w1 w2 r0 r1 r2 = -lorentzB v0 v1 v2 r0 r1 r2 ∧
    refl0 r0 r1 r2 w0 w1 w2 = v0 ∧
    refl1 r0 r1 r2 w0 w1 w2 = v1 ∧
    refl2 r0 r1 r2 w0 w1 w2 = v2 ∧
    lorentzB w0 w1 w2 w0 w1 w2 = lorentzB v0 v1 v2 v0 v1 v2 := by
  intro w0 w1 w2
  have hBwr : lorentzB w0 w1 w2 r0 r1 r2 = -lorentzB v0 v1 v2 r0 r1 r2 := by
    have hlin := lorentzB_sub_mul_left (2 * lorentzB v0 v1 v2 r0 r1 r2) v0 v1 v2 r0 r1 r2 r0 r1 r2
    change lorentzB w0 w1 w2 r0 r1 r2 =
      lorentzB v0 v1 v2 r0 r1 r2 - 2 * lorentzB v0 v1 v2 r0 r1 r2 * lorentzB r0 r1 r2 r0 r1 r2 at hlin
    rw [hlin, hroot]
    omega
  have hinv0 : refl0 r0 r1 r2 w0 w1 w2 = v0 := by
    dsimp only [refl0]; rw [hBwr, Int.mul_neg, Int.neg_mul]; dsimp only [w0, refl0]; omega
  have hinv1 : refl1 r0 r1 r2 w0 w1 w2 = v1 := by
    dsimp only [refl1]; rw [hBwr, Int.mul_neg, Int.neg_mul]; dsimp only [w1, refl1]; omega
  have hinv2 : refl2 r0 r1 r2 w0 w1 w2 = v2 := by
    dsimp only [refl2]; rw [hBwr, Int.mul_neg, Int.neg_mul]; dsimp only [w2, refl2]; omega
  have hiso : lorentzB w0 w1 w2 w0 w1 w2 = lorentzB v0 v1 v2 v0 v1 v2 := by
    have h1 := lorentzB_sub_mul_left (2 * lorentzB v0 v1 v2 r0 r1 r2) v0 v1 v2 r0 r1 r2 w0 w1 w2
    change lorentzB w0 w1 w2 w0 w1 w2 =
      lorentzB v0 v1 v2 w0 w1 w2 - 2 * lorentzB v0 v1 v2 r0 r1 r2 * lorentzB r0 r1 r2 w0 w1 w2 at h1
    have h2 : lorentzB v0 v1 v2 w0 w1 w2 = lorentzB w0 w1 w2 v0 v1 v2 :=
      lorentzB_symm v0 v1 v2 w0 w1 w2
    have h3 := lorentzB_sub_mul_left (2 * lorentzB v0 v1 v2 r0 r1 r2) v0 v1 v2 r0 r1 r2 v0 v1 v2
    change lorentzB w0 w1 w2 v0 v1 v2 =
      lorentzB v0 v1 v2 v0 v1 v2 - 2 * lorentzB v0 v1 v2 r0 r1 r2 * lorentzB r0 r1 r2 v0 v1 v2 at h3
    have h4 : lorentzB r0 r1 r2 w0 w1 w2 = lorentzB w0 w1 w2 r0 r1 r2 :=
      lorentzB_symm r0 r1 r2 w0 w1 w2
    have h5 : lorentzB r0 r1 r2 v0 v1 v2 = lorentzB v0 v1 v2 r0 r1 r2 :=
      lorentzB_symm r0 r1 r2 v0 v1 v2
    rw [h1, h2, h3, h4, h5, hBwr]
    rw [Int.mul_neg]
    omega
  exact ⟨hBwr, hinv0, hinv1, hinv2, hiso⟩

#print axioms three_orders_norm_minus_one_units
#print axioms quad_norm_unit_sign_flip_all_three
#print axioms lorentzian_reflection_involution_and_isometry

end ReflectiveHyperbolicLattices
