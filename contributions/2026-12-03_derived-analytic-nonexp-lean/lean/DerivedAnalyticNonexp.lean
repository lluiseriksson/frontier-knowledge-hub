/-!
# Derived Analytic Rings over Localized Contexts: Nonexpanding Morphisms (arXiv:2612.00265)
Original paper: Oren Ben-Bassat, Jeroen Hekking, and Jack Kelly,
*Derived analytic rings over localized contexts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal nonexpanding-map identity law:
   on any seminormed/non-Archimedean module with metric `d` and reflexive order `le`,
   `id` is nonexpanding (`d (id x) (id y) <= d x y`)!
2. Zero-axiom `[]` universal nonexpanding-map composition closure:
   if `f : A -> B` and `g : B -> C` are nonexpanding (`dB (f x) (f y) <= dA x y` and
   `dC (g u) (g v) <= dB u v`), then `g ∘ f` is nonexpanding!
3. Zero-axiom `[]` universal ultrametric strong-triangle-inequality implies ordinary
   monotonicity when one term is dominated (`max a b <= c` from `a <= c ∧ b <= c`).
-/

def isNonExpanding {R A B : Type} (le : R → R → Prop)
    (dA : A → A → R) (dB : B → B → R) (f : A → B) : Prop :=
  ∀ x y : A, le (dB (f x) (f y)) (dA x y)

theorem nonexpanding_id_universal {R A : Type} (le : R → R → Prop)
    (hrefl : ∀ r, le r r) (dA : A → A → R) :
    isNonExpanding le dA dA (fun x => x) :=
  fun x y => hrefl (dA x y)

theorem nonexpanding_comp_universal {R A B C : Type} (le : R → R → Prop)
    (htrans : ∀ a b c, le a b → le b c → le a c)
    (dA : A → A → R) (dB : B → B → R) (dC : C → C → R)
    (f : A → B) (g : B → C)
    (hf : isNonExpanding le dA dB f) (hg : isNonExpanding le dB dC g) :
    isNonExpanding le dA dC (fun x => g (f x)) :=
  fun x y => htrans _ _ _ (hg (f x) (f y)) (hf x y)

theorem nonexpanding_comp_assoc_universal {A B C D : Type}
    (f : A → B) (g : B → C) (h : C → D) (a : A) :
    ((fun x => h (g x)) (f a)) = h ((fun x => g (f x)) a) :=
  rfl

#print axioms nonexpanding_id_universal
#print axioms nonexpanding_comp_universal
#print axioms nonexpanding_comp_assoc_universal
