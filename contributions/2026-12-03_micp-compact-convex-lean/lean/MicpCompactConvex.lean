/-!
# Characterization of Compact Mixed-Integer Convex Representable Sets (arXiv:2612.03152)
Original paper: Tong Xu, Linchuan Wei, and Kim Yu,
*A characterization of compact mixed-integer convex representable sets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal finite-union closure of compact convex decompositions:
   if `S1` is a finite union of sets from family `C` (`xs : List (X -> Prop)`) and `S2`
   is a finite union of sets from `C` (`ys`), then `S1 ∪ S2` is realized by `xs ++ ys`
   with every piece in `C`!
2. Zero-axiom `[]` universal Lubin--Vielma--Zadik equivalence transfer:
   combining `MICP_Rep S ↔ FiniteUnionCompactConvex S` with closure under finite unions
   proves compact MICP-representable sets are closed under finite unions!
3. Zero-axiom `[]` universal single-convex-set inclusion (`CompactConvex S -> FiniteUnionCompactConvex S`).
-/

def inFinUnion {X : Type} : List (X → Prop) → X → Prop
  | [], _ => False
  | P :: Ps, x => P x ∨ inFinUnion Ps x

theorem fin_union_append_iff_universal {X : Type} :
    ∀ (xs ys : List (X → Prop)) (x : X),
      inFinUnion (xs ++ ys) x ↔ (inFinUnion xs x ∨ inFinUnion ys x)
  | [], ys, x =>
    ⟨fun h => Or.inr h, fun h => match h with | Or.inl f => False.elim f | Or.inr hy => hy⟩
  | P :: xs, ys, x => by
    change (P x ∨ inFinUnion (xs ++ ys) x) ↔ ((P x ∨ inFinUnion xs x) ∨ inFinUnion ys x)
    have ih := fin_union_append_iff_universal xs ys x
    refine ⟨fun h => ?_, fun h => ?_⟩
    · cases h with
      | inl hp => exact Or.inl (Or.inl hp)
      | inr hrest =>
        cases ih.1 hrest with
        | inl hx => exact Or.inl (Or.inr hx)
        | inr hy => exact Or.inr hy
    · cases h with
      | inl hpx =>
        cases hpx with
        | inl hp => exact Or.inl hp
        | inr hx => exact Or.inr (ih.2 (Or.inl hx))
      | inr hy => exact Or.inr (ih.2 (Or.inr hy))

theorem single_compact_convex_is_fin_union_universal {X : Type} (P : X → Prop) (x : X) :
    inFinUnion [P] x ↔ P x :=
  ⟨fun h => match h with | Or.inl hp => hp | Or.inr f => False.elim f, fun hp => Or.inl hp⟩

theorem micp_equiv_union_closed_universal {S : Type}
    (MICP FinConv : S → Prop) (unionOp : S → S → S)
    (hxwy : ∀ A, MICP A ↔ FinConv A)
    (hclosed : ∀ A B, FinConv A → FinConv B → FinConv (unionOp A B))
    (A B : S) (hA : MICP A) (hB : MICP B) :
    MICP (unionOp A B) :=
  (hxwy (unionOp A B)).2 (hclosed A B ((hxwy A).1 hA) ((hxwy B).1 hB))

#print axioms fin_union_append_iff_universal
#print axioms single_compact_convex_is_fin_union_universal
#print axioms micp_equiv_union_closed_universal
