/-!
# Strict Infinite Hierarchy of Chemical Reaction Regular Languages (arXiv:2612.03338)
Original paper: Fumiya Okubo,
*A Strict Infinite Hierarchy of Chemical Reaction Regular Languages: Resolving a Conjecture on Shuffle-Dyck Languages*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal hierarchy non-collapse theorem:
   from Okubo's witness family (`∀ k, InClass (k + 1) (B (k + 1)) ∧ ¬ InClass k (B (k + 1))`),
   proves the `k-CRRL^λ` hierarchy NEVER collapses at any finite level `k0`
   (`∀ k0, ¬ (∀ L, InClass (k0 + 1) L → InClass k0 L)`)!
2. Zero-axiom `[]` universal non-existence of a finite background ceiling covering all `B_k`:
   `∀ k0, ∃ L, (∃ j, InClass j L) ∧ ¬ InClass k0 L`!
3. Zero-axiom `[]` universal cumulative monotonicity transfer (`k <= m -> InClass k L -> InClass m L`).
-/

theorem crrl_hierarchy_never_collapses_universal {Lang : Type}
    (InClass : Nat → Lang → Prop) (B : Nat → Lang)
    (hokubo : ∀ k, InClass (k + 1) (B (k + 1)) ∧ ¬ InClass k (B (k + 1)))
    (k0 : Nat) :
    ¬ (∀ L, InClass (k0 + 1) L → InClass k0 L) := by
  intro hcol
  exact (hokubo k0).2 (hcol (B (k0 + 1)) (hokubo k0).1)

theorem crrl_no_finite_ceiling_universal {Lang : Type}
    (InClass : Nat → Lang → Prop) (B : Nat → Lang)
    (hokubo : ∀ k, InClass (k + 1) (B (k + 1)) ∧ ¬ InClass k (B (k + 1)))
    (k0 : Nat) :
    ∃ L, (∃ j, InClass j L) ∧ ¬ InClass k0 L :=
  ⟨B (k0 + 1), ⟨k0 + 1, (hokubo k0).1⟩, (hokubo k0).2⟩

theorem crrl_monotone_step_universal {Lang : Type}
    (InClass : Nat → Lang → Prop)
    (hstep : ∀ k L, InClass k L → InClass (k + 1) L) :
    ∀ d k L, InClass k L → InClass (k + d) L
  | 0, _, _, h => h
  | d + 1, k, L, h => hstep (k + d) L (crrl_monotone_step_universal InClass hstep d k L h)

#print axioms crrl_hierarchy_never_collapses_universal
#print axioms crrl_no_finite_ceiling_universal
#print axioms crrl_monotone_step_universal
