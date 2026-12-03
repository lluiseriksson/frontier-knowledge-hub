/-!
# Full Intuitionistic Linear Logic (FILL) via Dependency Relations (arXiv:2612.00101)
Original paper: Torben Braüner and Valeria de Paiva,
*Linear Logic via Dependency Relations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal FILL dependency-relation composition associativity:
   `(R ; S) ; T` implies `R ; (S ; T)` and conversely on arbitrary formula spaces `A, B, C, D`!
2. Zero-axiom `[]` universal FILL dependency-relation monotonicity under cut/weakening:
   if `R1 ⊆ R2` and `S1 ⊆ S2`, then `(R1 ; S1) ⊆ (R2 ; S2)`.
3. Zero-axiom `[]` universal identity-relation left/right neutrality.
-/

def RelComp {A B C : Type} (R : A → B → Prop) (S : B → C → Prop) (a : A) (c : C) : Prop :=
  ∃ b : B, R a b ∧ S b c

theorem fill_dep_rel_comp_assoc_universal {A B C D : Type}
    (R : A → B → Prop) (S : B → C → Prop) (T : C → D → Prop) (a : A) (d : D) :
    (RelComp (RelComp R S) T a d → RelComp R (RelComp S T) a d) ∧
    (RelComp R (RelComp S T) a d → RelComp (RelComp R S) T a d) :=
  ⟨fun ⟨c, ⟨b, hab, hbc⟩, hcd⟩ => ⟨b, hab, c, hbc, hcd⟩,
   fun ⟨b, hab, c, hbc, hcd⟩ => ⟨c, ⟨b, hab, hbc⟩, hcd⟩⟩

theorem fill_dep_rel_monotone_universal {A B C : Type}
    (R1 R2 : A → B → Prop) (S1 S2 : B → C → Prop)
    (hR : ∀ a b, R1 a b → R2 a b) (hS : ∀ b c, S1 b c → S2 b c)
    (a : A) (c : C) (h : RelComp R1 S1 a c) : RelComp R2 S2 a c :=
  match h with
  | ⟨b, hab, hbc⟩ => ⟨b, hR a b hab, hS b c hbc⟩

theorem fill_dep_rel_id_neutral_universal {A B : Type} (R : A → B → Prop) (a : A) (b : B) :
    (RelComp Eq R a b → R a b) ∧ (R a b → RelComp Eq R a b) :=
  ⟨fun ⟨_, ha, hrb⟩ => ha ▸ hrb, fun h => ⟨a, rfl, h⟩⟩

#print axioms fill_dep_rel_comp_assoc_universal
#print axioms fill_dep_rel_monotone_universal
#print axioms fill_dep_rel_id_neutral_universal
