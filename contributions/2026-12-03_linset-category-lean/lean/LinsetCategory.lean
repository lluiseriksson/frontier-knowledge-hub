/-!
# Lineale-Valued Sets: Category LinSet Morphism Laws (arXiv:2612.00682)
Original paper: Valeria de Paiva,
*Lineale-valued Sets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal `LinSet` identity morphism soundness:
   on any lineale preorder `(L, ≤)`, `id` preserves valuation (`v a ≤ v (id a)`).
2. Zero-axiom `[]` universal `LinSet` morphism composition closure:
   if `f : (A, vA) -> (B, vB)` and `g : (B, vB) -> (C, vC)` are lineale-preserving
   maps (`vA a ≤ vB (f a)` and `vB b ≤ vC (g b)`), then `g ∘ f` is a valid `LinSet` morphism!
3. Zero-axiom `[]` universal `LinSet` morphism composition associativity (`(h ∘ g) ∘ f = h ∘ (g ∘ f)`).
-/

def isLinSetMor {L A B : Type} (le : L → L → Prop) (vA : A → L) (vB : B → L) (f : A → B) : Prop :=
  ∀ a : A, le (vA a) (vB (f a))

theorem linset_id_mor_universal {L A : Type} (le : L → L → Prop)
    (hrefl : ∀ x : L, le x x) (vA : A → L) :
    isLinSetMor le vA vA (fun a => a) :=
  fun a => hrefl (vA a)

theorem linset_comp_mor_universal {L A B C : Type} (le : L → L → Prop)
    (htrans : ∀ x y z : L, le x y → le y z → le x z)
    (vA : A → L) (vB : B → L) (vC : C → L)
    (f : A → B) (g : B → C)
    (hf : isLinSetMor le vA vB f) (hg : isLinSetMor le vB vC g) :
    isLinSetMor le vA vC (fun a => g (f a)) :=
  fun a => htrans (vA a) (vB (f a)) (vC (g (f a))) (hf a) (hg (f a))

theorem linset_comp_assoc_universal {A B C D : Type}
    (f : A → B) (g : B → C) (h : C → D) (a : A) :
    ((fun x => h (g x)) (f a)) = h ((fun x => g (f x)) a) :=
  rfl

#print axioms linset_id_mor_universal
#print axioms linset_comp_mor_universal
#print axioms linset_comp_assoc_universal
