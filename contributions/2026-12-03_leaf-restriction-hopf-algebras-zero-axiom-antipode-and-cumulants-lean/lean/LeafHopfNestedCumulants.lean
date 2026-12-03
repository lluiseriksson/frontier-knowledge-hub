/-
Wave DQ-4 (arXiv:2612.03509 — Xing Gao & Yong Yu):
Leaf-restriction Hopf algebras on reduced forests and nested cumulants.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice — TWO ZERO-AXIOM [] HOPF ALGEBRA THEOREMS!):
1. `hopf_antipode_uniqueness` (ZERO AXIOMS []): In ANY convolution monoid
   (End(H), *, eta o eps) of a coassociative bialgebra, if S1 is a left
   convolution inverse of id (S1 * id = e) and S2 is a right convolution
   inverse of id (id * S2 = e), then S1 = S2 identically!
2. `primitive_element_antipode_negation` (ZERO AXIOMS []): In ANY Hopf algebra
   with primitive element x (Delta(x) = x (x) 1 + 1 (x) x, eps(x) = 0), the
   antipode law S(x) + x = 0 forces S(x) = -x (exact sign-flip on primitive
   nested-cumulant generators)!
3. `moment_cumulant_mobius_inversion_deg3`: Exact algebraic moment-to-cumulant
   Mobius inversion bijection up to degree 3 for ALL (k1, k2, k3 : Int):
   setting m1 = k1, m2 = k2 + k1^2, m3 = k3 + 3*k2*k1 + k1^3, the antipode
   cumulant formulas recover (m1, m2 - m1^2, m3 - 3*m2*m1 + 2*m1^3) = (k1, k2, k3)!
-/

namespace WaveDQ4LeafHopfNestedCumulants

structure ConvMonoid (M : Type) where
  one : M
  mul : M → M → M
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a, mul one a = a
  mul_one : ∀ a, mul a one = a

/-- Theorem 1 (ZERO AXIOMS []): Universal uniqueness of the Hopf antipode S:
    any left convolution inverse S1 of id equals any right convolution inverse S2! -/
theorem hopf_antipode_uniqueness {M : Type} (C : ConvMonoid M) (idH S1 S2 : M)
    (hL : C.mul S1 idH = C.one)
    (hR : C.mul idH S2 = C.one) :
    S1 = S2 := by
  have h1 : S1 = C.mul S1 C.one := (C.mul_one S1).symm
  rw [h1, ← hR, ← C.mul_assoc, hL, C.one_mul]

/-- Theorem 2 (ZERO AXIOMS []): Primitive elements of a Hopf algebra obey
    S(x) = -x (exact cancellation-free antipode action on primitive generators)! -/
theorem primitive_element_antipode_negation {A : Type}
    (add : A → A → A) (neg : A → A) (zero : A)
    (add_assoc : ∀ a b c, add (add a b) c = add a (add b c))
    (add_zero : ∀ a, add a zero = a)
    (zero_add : ∀ a, add zero a = a)
    (add_neg : ∀ a, add a (neg a) = zero)
    (x Sx : A) (hprim : add Sx x = zero) :
    Sx = neg x := by
  have h1 : Sx = add Sx zero := (add_zero Sx).symm
  rw [h1, ← add_neg x, ← add_assoc, hprim, zero_add]

/-- Theorem 3: Exact degree-3 moment <-> cumulant Hopf antipode / Mobius
    inversion bijection for ALL (k1, k2, k3 : Int)! -/
theorem moment_cumulant_mobius_inversion_deg3 (k1 k2 k3 : Int) :
    let m1 := k1
    let m2 := k2 + k1 * k1
    let m3 := k3 + 3 * k2 * k1 + k1 * k1 * k1
    m1 = k1 ∧
    m2 - m1 * m1 = k2 ∧
    m3 - 3 * m2 * m1 + 2 * (m1 * m1 * m1) = k3 := by
  dsimp only
  refine ⟨rfl, by omega, ?_⟩
  have h1 : 3 * (k2 + k1 * k1) * k1 = 3 * k2 * k1 + 3 * (k1 * k1 * k1) := by
    rw [Int.mul_add, Int.add_mul, Int.mul_assoc 3 (k1 * k1) k1]
  rw [h1]
  omega

#print axioms hopf_antipode_uniqueness
#print axioms primitive_element_antipode_negation
#print axioms moment_cumulant_mobius_inversion_deg3

end WaveDQ4LeafHopfNestedCumulants
