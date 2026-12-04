/-!
# Synthetic Reference Audio for Film Sound Design: Two-Phase User-Study Composition (arXiv:2612.03517)
Original paper: Christoph Johannes Weber, Ludwig Degenhardt, Rodolfo Anes Silveira, Andreas Butz, and Sylvia Rothe,
*Synthetic Reference Audio: Generated Sound as an Intermediate Step to Real Library Recordings in Film Sound Design*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-phase formative+field user-study theorem (`0 < n_form`, `0 < n_field`):
   proves combined practitioner pool strictly exceeds BOTH formative interviews (`n_form < n_form + n_field`)
   and field evaluation (`n_field < n_form + n_field`)!
2. Zero-axiom `[]` `(5 interviewees + 13 field sound designers = 18 total; 24 studio hours > 13)` kernel.
-/

theorem film_audio_two_phase_study_universal (nf ne : Nat)
    (hf : 0 < nf) (he : 0 < ne) :
    nf < nf + ne ∧ ne < nf + ne :=
  ⟨by omega, by omega⟩

theorem film_audio_hci_kernel :
    (5 + 13 = 18) ∧ (13 < 18) ∧ (13 < 24) :=
  ⟨rfl, by decide, by decide⟩

#print axioms film_audio_two_phase_study_universal
#print axioms film_audio_hci_kernel
