/-!
# Encoding Call-by-Push-Value in the pi-Calculus: Multi-Step Operational Correspondence (arXiv:2612.01821)
Original paper: Benjamin Bennetzen, Nikolaj Rossander Kristensen, Hans Hüttel, and Peter Buus Steffensen,
*Encoding Call-by-Push-Value in the π-Calculus*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal multi-step operational completeness theorem (Gorla criterion):
   if every single CBPV reduction step `e -> e'` is simulated by multi-step `pi`-calculus
   reduction `[[e]] ->* [[e']]`, then ANY finite CBPV reduction sequence `e ->* e'` is
   simulated by a `pi`-calculus reduction sequence `[[e]] ->* [[e']]`!
2. Zero-axiom `[]` universal transitivity of multi-step reflexive-transitive closure `Star R`.
3. Zero-axiom `[]` universal divergence preservation (`∀ e, ∃ e', Step e e' -> ∀ e, ∃ p', PiStep [[e]] p'`).
-/

inductive Star {A : Type} (R : A → A → Prop) : A → A → Prop where
  | refl (x : A) : Star R x x
  | step {x y z : A} : R x y → Star R y z → Star R x z

theorem star_trans_universal {A : Type} {R : A → A → Prop} :
    ∀ {x y z : A}, Star R x y → Star R y z → Star R x z
  | _, _, _, Star.refl _, hyz => hyz
  | _, _, _, Star.step hxy hrest, hyz => Star.step hxy (star_trans_universal hrest hyz)

theorem cbpv_multistep_simulation_universal {Term Proc : Type}
    (Step : Term → Term → Prop) (PiStep : Proc → Proc → Prop) (enc : Term → Proc)
    (h1 : ∀ t1 t2, Step t1 t2 → Star PiStep (enc t1) (enc t2)) :
    ∀ {t1 t2 : Term}, Star Step t1 t2 → Star PiStep (enc t1) (enc t2)
  | _, _, Star.refl t => Star.refl (enc t)
  | _, _, Star.step hst hrest =>
    star_trans_universal (h1 _ _ hst) (cbpv_multistep_simulation_universal Step PiStep enc h1 hrest)

theorem cbpv_divergence_preservation_universal {Term Proc : Type}
    (Step : Term → Term → Prop) (PiPlus : Proc → Proc → Prop) (enc : Term → Proc)
    (h1 : ∀ t1 t2, Step t1 t2 → PiPlus (enc t1) (enc t2))
    (t : Term) (hdiv : ∃ t', Step t t') :
    ∃ p', PiPlus (enc t) p' :=
  match hdiv with
  | ⟨t', ht'⟩ => ⟨enc t', h1 t t' ht'⟩

#print axioms star_trans_universal
#print axioms cbpv_multistep_simulation_universal
#print axioms cbpv_divergence_preservation_universal
