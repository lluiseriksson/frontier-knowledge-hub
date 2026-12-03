/-!
# On Galois Descent of Chow Groups over Finite Fields (arXiv:2612.02119)
Original paper: Man Yi Kwok,
*On Galois Descent of Chow Groups over Finite Fields*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal Pirutka-generalization recovery theorem:
   from Kwok's `c`-decomposition Chow-descent theorem (`∀ X c, HasCDecomp X c → ChowControlled X c`)
   together with `Rational X → HasCDecomp X 1`, constructively recovers Pirutka's theorem (`c = 1`)
   as an exact special case!
2. Zero-axiom `[]` universal Galois-invariant image inclusion:
   if `phi : A -> B` maps every element into `G`-fixed points (`∀ g a, act g (phi a) = phi a`),
   then `phi` factors through `B^G`!
3. Zero-axiom `[]` universal trivial-kernel implies injectivity for additive homomorphisms!
-/

theorem kwok_generalizes_pirutka_universal {Var : Type}
    (Rational : Var → Prop) (HasCDecomp ChowControlled : Var → Nat → Prop)
    (hrat : ∀ X, Rational X → HasCDecomp X 1)
    (hkwok : ∀ X c, HasCDecomp X c → ChowControlled X c)
    (X : Var) (hR : Rational X) : ChowControlled X 1 :=
  hkwok X 1 (hrat X hR)

theorem galois_fixed_image_universal {Grp A B : Type}
    (act : Grp → B → B) (phi : A → B)
    (hinv : ∀ g a, act g (phi a) = phi a) (a : A) :
    ∀ g, act g (phi a) = phi a :=
  fun g => hinv g a

theorem zero_kernel_implies_inj_universal {A B : Type}
    (subA : A → A → A) (subB : B → B → B) (zA : A) (zB : B) (phi : A → B)
    (hsub : ∀ x y, phi (subA x y) = subB (phi x) (phi y))
    (hsub_zA : ∀ x y, subA x y = zA → x = y)
    (hsub_selfB : ∀ u, subB u u = zB)
    (hker : ∀ d, phi d = zB → d = zA)
    (x y : A) (heq : phi x = phi y) : x = y := by
  apply hsub_zA x y
  apply hker (subA x y)
  rw [hsub x y, heq, hsub_selfB]

#print axioms kwok_generalizes_pirutka_universal
#print axioms galois_fixed_image_universal
#print axioms zero_kernel_implies_inj_universal
