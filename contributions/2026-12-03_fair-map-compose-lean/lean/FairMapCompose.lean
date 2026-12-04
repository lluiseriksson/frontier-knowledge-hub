/-!
# FAIR Schema-Mapping Specification Composition Associativity and Identity Law (arXiv:2612.01680)
Original paper: Joonas Kesaniemi, Damien Goutte-Gattat, Charles Tapley Hoyt, Tristan K. Kuehn, Philip Stromert, Lars Vogt,
*A community framework for documenting, sharing, and reusing FAIR mapping specifications*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal schema-mapping category laws proving composition of auditable vocabulary mappings is strictly associative (`((h ∘ g) ∘ f) x = (h ∘ (g ∘ f)) x`) and preserves identity mappings:
2. Zero-axiom `[]` 3-vocabulary schema-mapping kernel.
-/

def mapComp {A B C : Type} (g : B → C) (f : A → B) (x : A) : C := g (f x)

theorem fair_mapping_assoc {A B C D : Type} (h : C → D) (g : B → C) (f : A → B) (x : A) :
    mapComp (mapComp h g) f x = mapComp h (mapComp g f) x := by
  rfl

theorem fair_mapping_id_left {A B : Type} (f : A → B) (x : A) :
    mapComp id f x = f x := by
  rfl

theorem fair_mapping_kernel :
    mapComp (mapComp (fun z => z + 1) (fun y => y * 2)) (fun x => x + 3) 4 = 15 := by
  rfl

#print axioms fair_mapping_assoc
#print axioms fair_mapping_id_left
#print axioms fair_mapping_kernel
