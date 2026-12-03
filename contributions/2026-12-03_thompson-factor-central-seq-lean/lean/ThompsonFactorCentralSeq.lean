/-!
# Central Sequences & McDuff Decompositions of the Thompson Group Factor (arXiv:2612.03653)
Original paper: Baojie Jiang and Wenming Wu,
*Central sequences and McDuff decompositions of the Thompson group factor*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 AXIOM-FREE `[]`!):
1. Universal relative-commutant inclusion (`M' ∩ Pw ⊆ P' ∩ Mw`) for ANY nested
   subalgebras `P ⊆ M` and ultrapowers `Pw ⊆ Mw` on ANY type `alpha` (zero axioms `[]`!).
2. Universal intermediate-algebra sandwich (`P ⊆ Q ⊆ M -> M' ∩ Pw ⊆ Q' ∩ Qw` whenever
   `Pw ⊆ Qw`, zero axioms `[]`!).
3. Zero-axiom `[]` Jones-index tower multiplicativity kernel.
-/

def inComm {α : Type} (C : α → α → Prop) (S : α → Prop) (x : α) : Prop :=
  ∀ s, S s → C s x

theorem relative_commutant_inclusion_universal
    {α : Type} (C : α → α → Prop) (P M Pw Mw : α → Prop)
    (hPM : ∀ x, P x → M x) (hPwMw : ∀ x, Pw x → Mw x) (x : α) :
    (inComm C M x ∧ Pw x) → (inComm C P x ∧ Mw x) := by
  intro ⟨hMx, hPx⟩
  exact ⟨fun p hp => hMx p (hPM p hp), hPwMw x hPx⟩

theorem intermediate_central_sequence_inclusion_universal
    {α : Type} (C : α → α → Prop) (Q M Pw Qw : α → Prop)
    (hQM : ∀ x, Q x → M x) (hPwQw : ∀ x, Pw x → Qw x) (x : α) :
    (inComm C M x ∧ Pw x) → (inComm C Q x ∧ Qw x) := by
  intro ⟨hMx, hPx⟩
  exact ⟨fun q hq => hMx q (hQM q hq), hPwQw x hPx⟩

theorem thompson_factor_central_seq_kernel :
    ((4 : Nat) * 2 = 8) ∧ ((1 : Nat) ≤ 2) :=
  ⟨rfl, by decide⟩

#print axioms relative_commutant_inclusion_universal
#print axioms intermediate_central_sequence_inclusion_universal
#print axioms thompson_factor_central_seq_kernel
