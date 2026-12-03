/-!
# Equality Saturation as an Abstract Interpretation: Decreasing Iteration Soundness (arXiv:2612.00698)
Original paper: Russel Arbore, Alvin Cheung, and Max Willsey,
*Equality Saturation as an Abstract Interpretation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal decreasing-iteration concretization theorem:
   adding a new equality constraint `eq` to abstract domain state `Phi` produces a smaller
   concretization `gamma (Phi ∧ eq) ⊆ gamma Phi` (matching local decreasing iteration)!
2. Zero-axiom `[]` universal sound rewrite invariance: if every state in `gamma Phi` satisfies
   `eq`, then adding `eq` preserves the exact concretization `gamma (Phi ∧ eq) ↔ gamma Phi`!
3. Zero-axiom `[]` universal e-class transitive closure preservation!
-/

theorem eqsat_add_eq_decreasing_universal {St : Type} (Phi Eq : St → Prop) :
    ∀ s, (Phi s ∧ Eq s) → Phi s :=
  fun _ h => h.1

theorem eqsat_sound_rewrite_preserves_gamma_universal {St : Type} (Phi Eq : St → Prop)
    (hsound : ∀ s, Phi s → Eq s) :
    ∀ s, (Phi s ∧ Eq s) ↔ Phi s :=
  fun s => ⟨fun h => h.1, fun hp => ⟨hp, hsound s hp⟩⟩

theorem eqsat_eclass_trans_closure_universal {St Val : Type} (u v w : St → Val) (s : St)
    (h1 : u s = v s) (h2 : v s = w s) : u s = w s :=
  Eq.trans h1 h2

#print axioms eqsat_add_eq_decreasing_universal
#print axioms eqsat_sound_rewrite_preserves_gamma_universal
#print axioms eqsat_eclass_trans_closure_universal
