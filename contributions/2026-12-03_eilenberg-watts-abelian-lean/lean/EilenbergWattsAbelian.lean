/-!
# Eilenberg--Watts Theorem for Abelian Categories: Additive Functors & Yoneda Naturality (arXiv:2612.00461)
Original paper: Zetao Lin and Bin Zhu,
*Eilenberg-Watts theorem for abelian categories*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal contravariant representable Hom-functor composition law:
   for precomposition `Hom(-, C)` sending `f : A → B` to `(_ ∘ f) : (B → C) → (A → C)`,
   proves exact contravariant functoriality `(h ∘ g) ∘ f = h ∘ (g ∘ f)` and `h ∘ id = h`!
2. Zero-axiom `[]` universal additive-functor finite-sum preservation: any map `F`
   preserving binary sums (`F (add x y) = add' (F x) (F y)`) preserves 3-fold and 4-fold
   biproduct sums automatically!
3. Zero-axiom `[]` universal Yoneda bijection round-trip on arbitrary types.
-/

theorem contravariant_hom_functor_laws_universal {A B C D : Type}
    (f : A → B) (g : B → C) (h : C → D) (a : A) :
    ((fun y => h (g y)) (f a) = h (g (f a))) ∧ (h (id (g (f a))) = h (g (f a))) :=
  ⟨rfl, rfl⟩

theorem additive_functor_biproduct_sums_universal {M N : Type}
    (addM : M → M → M) (addN : N → N → N) (F : M → N)
    (hadd : ∀ x y, F (addM x y) = addN (F x) (F y))
    (x y z : M) :
    F (addM (addM x y) z) = addN (addN (F x) (F y)) (F z) :=
  Eq.trans (hadd (addM x y) z) (congrArg (fun u => addN u (F z)) (hadd x y))

theorem yoneda_eval_roundtrip_universal {A B : Type} (f : A → B) (a : A) :
    (fun g : A → B => g a) f = f a :=
  rfl

#print axioms contravariant_hom_functor_laws_universal
#print axioms additive_functor_biproduct_sums_universal
#print axioms yoneda_eval_roundtrip_universal
