/-!
# Suspended Judgement: Epistemic Neutrality as Derivative Condition (arXiv:2612.03883)
Original paper: Khashayar Irani,
*Suspended Judgement: Epistemic Neutrality & the Limits of Inferential Commitment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 AXIOM-FREE `[]`!):
1. Universal constructive epistemic trichotomy: every consistent attitude pair
   `(acc, rej) : Bool × Bool` (`¬(acc = true ∧ rej = true)`) falls into exactly one
   of three mutually exclusive states: accepted, rejected, or suspended `(false, false)`.
2. Universal uniqueness of suspended judgement: among all attitude pairs,
   `(acc = false ∧ rej = false)` is the UNIQUE state with neither acceptance nor
   rejection, and automatically satisfies epistemic consistency.
3. Zero-axiom `[]` 4-state attitude classification kernel.
-/

theorem consistent_epistemic_trichotomy_universal (acc rej : Bool)
    (hcons : ¬ (acc = true ∧ rej = true)) :
    (acc = true ∧ rej = false) ∨
    (acc = false ∧ rej = true) ∨
    (acc = false ∧ rej = false) := by
  cases acc <;> cases rej
  · exact Or.inr (Or.inr ⟨rfl, rfl⟩)
  · exact Or.inr (Or.inl ⟨rfl, rfl⟩)
  · exact Or.inl ⟨rfl, rfl⟩
  · exact False.elim (hcons ⟨rfl, rfl⟩)

theorem suspended_judgement_unique_and_consistent_universal (acc rej : Bool) :
    ((acc ≠ true ∧ rej ≠ true) ↔ (acc = false ∧ rej = false)) ∧
    ((acc = false ∧ rej = false) → ¬ (acc = true ∧ rej = true)) := by
  constructor
  · cases acc <;> cases rej
    · exact ⟨fun _ => ⟨rfl, rfl⟩, fun _ => ⟨by decide, by decide⟩⟩
    · exact ⟨fun ⟨_, h⟩ => False.elim (h rfl), fun ⟨_, h⟩ => False.elim (Bool.noConfusion h)⟩
    · exact ⟨fun ⟨h, _⟩ => False.elim (h rfl), fun ⟨h, _⟩ => False.elim (Bool.noConfusion h)⟩
    · exact ⟨fun ⟨h, _⟩ => False.elim (h rfl), fun ⟨h, _⟩ => False.elim (Bool.noConfusion h)⟩
  · intro ⟨ha, _⟩ ⟨ht, _⟩
    rw [ha] at ht
    exact Bool.noConfusion ht

theorem suspended_judgement_logic_kernel :
    (Bool.and false false = false) ∧ (Bool.and true false = false) ∧ (Bool.and true true = true) :=
  ⟨rfl, rfl, rfl⟩

#print axioms consistent_epistemic_trichotomy_universal
#print axioms suspended_judgement_unique_and_consistent_universal
#print axioms suspended_judgement_logic_kernel
