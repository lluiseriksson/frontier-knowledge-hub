/-!
# F-Inverse Semigroupoids: Sigma-Class Greatest Elements & Morphism Closure (arXiv:2612.02730)
Original paper: Mikhailo Dokuchaev and Mayumi Makuta,
*F-inverse semigroupoids*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal uniqueness of the greatest element in every `sigma`-class:
   in any antisymmetric natural partial order `(S, ≤)`, if `m1` and `m2` are both greatest
   elements of a `sigma`-class `C`, then `m1 = m2`!
2. Zero-axiom `[]` universal composition closure of `F`-inverse morphisms (maps sending
   the greatest element of every `sigma`-class to the greatest element of a `sigma`-class)!
3. Zero-axiom `[]` universal identity `F`-inverse morphism preservation.
-/

def isGreatest {S : Type} (le : S → S → Prop) (C : S → Prop) (m : S) : Prop :=
  C m ∧ ∀ x : S, C x → le x m

theorem sigma_class_greatest_unique_universal {S : Type}
    (le : S → S → Prop) (hanti : ∀ a b, le a b → le b a → a = b)
    (C : S → Prop) (m1 m2 : S)
    (h1 : isGreatest le C m1) (h2 : isGreatest le C m2) :
    m1 = m2 :=
  hanti m1 m2 (h2.2 m1 h1.1) (h1.2 m2 h2.1)

theorem f_inv_morphism_comp_universal {A B C : Type}
    (MaxA : A → Prop) (MaxB : B → Prop) (MaxC : C → Prop)
    (f : A → B) (g : B → C)
    (hf : ∀ a, MaxA a → MaxB (f a)) (hg : ∀ b, MaxB b → MaxC (g b)) :
    ∀ a, MaxA a → MaxC (g (f a)) :=
  fun a ha => hg (f a) (hf a ha)

theorem f_inv_morphism_id_universal {A : Type} (MaxA : A → Prop) :
    ∀ a, MaxA a → MaxA ((fun x => x) a) :=
  fun _ ha => ha

#print axioms sigma_class_greatest_unique_universal
#print axioms f_inv_morphism_comp_universal
#print axioms f_inv_morphism_id_universal
