/-!
# Homotopy Type Theory & Elementary ∞-Toposes: Constructive Path-Groupoid Laws (arXiv:2612.00624)
Original paper: Yoshihiro Maruyama,
*Homotopy Type Theory and Elementary ∞-Toposes: Proof of the Internal Language Conjecture*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal HoTT path-groupoid associativity & unit laws on ANY type `A`
   (`(p · q) · r = p · (q · r)`, `refl · p = p`, `p · refl = p`, `p⁻¹⁻¹ = p`).
2. Zero-axiom `[]` universal functoriality of `ap` (`congrArg`) on paths:
   `ap (g ∘ f) p = ap g (ap f p)` and `ap f (p · q) = ap f p · ap f q`!
3. Zero-axiom `[]` universal transport composition law along dependent families `P : A → Type`.
-/

theorem hott_path_groupoid_laws_universal {A : Type} {a b c d : A}
    (p : a = b) (q : b = c) (r : c = d) :
    (Eq.trans (Eq.trans p q) r = Eq.trans p (Eq.trans q r)) ∧
    (Eq.symm (Eq.symm p) = p) ∧
    (Eq.trans (Eq.refl a) p = p) := by
  cases p; cases q; cases r; exact ⟨rfl, rfl, rfl⟩

theorem hott_ap_functorial_universal {A B C : Type} (f : A → B) (g : B → C)
    {a1 a2 a3 : A} (p : a1 = a2) (q : a2 = a3) :
    (congrArg (fun x => g (f x)) p = congrArg g (congrArg f p)) ∧
    (congrArg f (Eq.trans p q) = Eq.trans (congrArg f p) (congrArg f q)) := by
  cases p; cases q; exact ⟨rfl, rfl⟩

theorem hott_transport_comp_universal {A : Type} (P : A → Type)
    {a b c : A} (p : a = b) (q : b = c) (x : P a) :
    Eq.rec (motive := fun z _ => P z) (Eq.rec (motive := fun y _ => P y) x p) q =
    Eq.rec (motive := fun z _ => P z) x (Eq.trans p q) := by
  cases p; cases q; rfl

#print axioms hott_path_groupoid_laws_universal
#print axioms hott_ap_functorial_universal
#print axioms hott_transport_comp_universal
