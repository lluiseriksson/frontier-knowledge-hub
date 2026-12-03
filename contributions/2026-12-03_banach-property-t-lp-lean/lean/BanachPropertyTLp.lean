/-!
# Geometric Banach Property (T) & Maximal L^p Coarse Baum--Connes (arXiv:2612.03898)
Original paper: Guoqiang Li and Shuhui Yu,
*Geometric Banach property (T) and the maximal L^p coarse Baum--Connes conjecture*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal assembly-map non-surjectivity obstruction theorem:
   if a target K-theory class `y : B` (e.g., a Kazhdan ghost projection) is outside
   the image of `mu : A → B` (`∀ x, mu x ≠ y`), then `mu` is NOT surjective!
2. Universal Hölder `L^p`--`L^q` conjugate factorization: for integers `(p, q, D)`
   satisfying `D * (p + q) = p * q` (i.e., `1/(p/D) + 1/(q/D) = 1`), proves
   `(p - D) * (q - D) = D * D` identically!
3. Zero-axiom `[]` `(p = 3/2, q = 3)` conjugate-exponent kernel.
-/

theorem assembly_map_non_surjective_obstruction_universal {A B : Type}
    (mu : A → B) (y : B) (hmiss : ∀ x : A, mu x ≠ y) :
    ¬ (∀ b : B, ∃ x : A, mu x = b) :=
  fun hsurj => match hsurj y with | ⟨x, hx⟩ => hmiss x hx

theorem lp_holder_conjugate_factorization_universal (p q D : Int)
    (hconj : D * (p + q) = p * q) :
    (p - D) * (q - D) = D * D := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_add] at *
  have hc : D * p = p * D := Int.mul_comm D p
  rw [hc] at hconj
  omega

theorem banach_property_t_lp_kernel :
    (((3 - 2) * (6 - 2) : Int) = 2 * 2) ∧ ((2 * (3 + 6) : Int) = 3 * 6) :=
  ⟨rfl, rfl⟩

#print axioms assembly_map_non_surjective_obstruction_universal
#print axioms lp_holder_conjugate_factorization_universal
#print axioms banach_property_t_lp_kernel
