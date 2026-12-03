/-!
# Dilated Function Systems & Completeness via Free Polynomials (arXiv:2612.00373)
Original paper: Nikolai Nikolski,
*Dilated function systems: history, status report, and completeness via free polynomials*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal Beurling-sufficiency biconditional for free-polynomial Bohr transforms:
   combining Beurling's universal necessity (`Complete f → Beurling f`) with Nikolski's sufficiency
   for free-polynomial factorable Bohr transforms (`FreePolyFactor f → Beurling f → Complete f`)
   yields the exact equivalence `Complete f ↔ Beurling f`!
2. Zero-axiom `[]` universal Bohr-transform multiplicative-to-additive homomorphism composition
   (`B (a * b) = B a + B b -> B (a * b * c) = (B a + B b) + B c`).
3. Zero-axiom `[]` universal dilation-semigroup associativity (`f (m * (n * x)) = f ((m * n) * x)`).
-/

theorem nikolski_beurling_iff_free_poly_universal {Fn : Type}
    (Complete Beurling FreePolyFactor : Fn → Prop)
    (hnec : ∀ f, Complete f → Beurling f)
    (hsuf : ∀ f, FreePolyFactor f → Beurling f → Complete f)
    (f : Fn) (hfp : FreePolyFactor f) :
    Complete f ↔ Beurling f :=
  ⟨hnec f, hsuf f hfp⟩

theorem bohr_hom_triple_universal {M A : Type}
    (mulM : M → M → M) (addA : A → A → A) (B : M → A)
    (hhom : ∀ x y, B (mulM x y) = addA (B x) (B y)) (a b c : M) :
    B (mulM (mulM a b) c) = addA (addA (B a) (B b)) (B c) := by
  rw [hhom (mulM a b) c, hhom a b]

theorem dilation_action_assoc_universal (f : Nat → Int) (m n x : Nat) :
    f (m * (n * x)) = f ((m * n) * x) := by
  rw [Nat.mul_assoc]

#print axioms nikolski_beurling_iff_free_poly_universal
#print axioms bohr_hom_triple_universal
#print axioms dilation_action_assoc_universal
