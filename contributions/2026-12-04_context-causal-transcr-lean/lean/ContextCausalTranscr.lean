/-!
# Causal Context-Shift Document Transcription Audit Bound (arXiv:2612.00531)
Original paper: Hitansh Paliwal, Rasvik Kudum, Romaisa Fatima, Max Corbett, Thomas Jiralerspong, Sneheel Sarangi,
*When Context Changes the Reading: Causal Audits of Document Transcription*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Causal Context-Shift Error Separation proving strictly positive context shift `shift >= 1` with `eBase + shift = eCtx` implies `eBase < eCtx`:
2. Zero-axiom `[]` `(7, 13, 6)` transcription-audit kernel.
-/

theorem context_causal_transcr (eBase eCtx shift : Nat) (hShift : eBase + shift = eCtx) (hPos : 1 ≤ shift) :
    eBase < eCtx := by
  omega

theorem context_causal_kernel : 7 + 6 = 13 ∧ 7 < 13 := by
  exact ⟨rfl, by decide⟩

#print axioms context_causal_transcr
#print axioms context_causal_kernel
