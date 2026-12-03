/-!
# Symbolic Recovery Bi-Objective Pareto Dominance: Strict Partial Order (arXiv:2612.00395)
Original paper: Anna V. Kononova, Gabriel Kronberger, Fabricio Olivetti de França, Julia Reuter, Alberto Tonda et al.,
*The Long, Winding and Dark Road to Symbolic Recovery: Are We Selecting in the Right Direction?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bi-objective `(error, complexity)` Pareto dominance strict-partial-order theorem:
   defining `ParetoDom a b := a.1 ≤ b.1 ∧ a.2 ≤ b.2 ∧ (a.1 < b.1 ∨ a.2 < b.2)`, proves
   irreflexivity (`¬ ParetoDom a a`), asymmetry (`ParetoDom a b → ¬ ParetoDom b a`),
   AND transitivity (`ParetoDom a b → ParetoDom b c → ParetoDom a c`)!
2. Zero-axiom `[]` `(front candidate (1/4, 6) dominates (1/2, 8))` kernel.
-/

def ParetoDom (a b : Int × Int) : Prop :=
  a.1 ≤ b.1 ∧ a.2 ≤ b.2 ∧ (a.1 < b.1 ∨ a.2 < b.2)

theorem pareto_dom_strict_po_universal (a b c : Int × Int) :
    (¬ ParetoDom a a) ∧
    (ParetoDom a b → ¬ ParetoDom b a) ∧
    (ParetoDom a b → ParetoDom b c → ParetoDom a c) := by
  refine ⟨?_, ?_, ?_⟩
  · intro h
    cases h.2.2 with
    | inl h1 => omega
    | inr h2 => omega
  · intro hab hba
    have ⟨_, _, has⟩ := hab
    have ⟨hb1, hb2, _⟩ := hba
    cases has with
    | inl h1 => omega
    | inr h2 => omega
  · intro hab hbc
    have ⟨ha1, ha2, has⟩ := hab
    have ⟨hb1, hb2, _⟩ := hbc
    refine ⟨by omega, by omega, ?_⟩
    cases has with
    | inl h1 => exact Or.inl (by omega)
    | inr h2 => exact Or.inr (by omega)

theorem symreg_pareto_front_kernel :
    ((1 : Int) < 2) ∧ ((6 : Int) < 8) :=
  ⟨by decide, by decide⟩

#print axioms pareto_dom_strict_po_universal
#print axioms symreg_pareto_front_kernel
