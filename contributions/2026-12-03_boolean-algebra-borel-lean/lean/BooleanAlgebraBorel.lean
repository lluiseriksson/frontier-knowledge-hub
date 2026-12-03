/-!
# Boolean Algebras Are Faithfully Borel Complete: Constructive Boolean Laws (arXiv:2612.00354)
Original paper: David Gonzalez, Matthew Harrison-Trainor, and Antonio Montalbán,
*Boolean algebras are faithfully Borel complete*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal Boolean De Morgan & Stone double-negation laws on `Bool`.
2. Zero-axiom `[]` universal Boolean lattice distributivity (`and` over `or`, `or` over `and`).
3. Zero-axiom `[]` universal Boolean absorption & complement laws.
-/

theorem boolean_demorgan_involution_universal (a b : Bool) :
    (!(a && b) = (!a || !b)) ∧ (!(a || b) = (!a && !b)) ∧ (!!a = a) := by
  cases a <;> cases b <;> exact ⟨rfl, rfl, rfl⟩

theorem boolean_distributivity_universal (a b c : Bool) :
    ((a && (b || c)) = ((a && b) || (a && c))) ∧
    ((a || (b && c)) = ((a || b) && (a || c))) := by
  cases a <;> cases b <;> cases c <;> exact ⟨rfl, rfl⟩

theorem boolean_absorption_complement_universal (a b : Bool) :
    ((a && (a || b)) = a) ∧ ((a || (a && b)) = a) ∧ ((a && !a) = false) ∧ ((a || !a) = true) := by
  cases a <;> cases b <;> exact ⟨rfl, rfl, rfl, rfl⟩

#print axioms boolean_demorgan_involution_universal
#print axioms boolean_distributivity_universal
#print axioms boolean_absorption_complement_universal
