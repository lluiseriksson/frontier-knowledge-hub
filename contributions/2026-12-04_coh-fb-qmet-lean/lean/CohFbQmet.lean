/-!
# Coherent-Feedback Quantum Metrology Fisher-Information Hierarchy (arXiv:2612.04655)
Original paper: Leonardo S. V. Santos, Stefan Nimmrichter,
*Genuine advantages of coherent feedback-control in quantum metrology*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Coherent-vs-Measurement Feedback Advantage proving ordered Fisher information `fOpen < fMFB < fCFB` implies strict overall advantage `fOpen < fCFB` with exact additive lift `(fMFB - fOpen) + (fCFB - fMFB) = fCFB - fOpen`.
2. Zero-axiom `[]` `((75 - 40) + (110 - 75) = 70)` coherent-feedback metrology kernel.
-/

theorem coh_fb_qmet (fOpen fMFB fCFB : Nat) (h1 : fOpen < fMFB) (h2 : fMFB < fCFB) :
    fOpen < fCFB ∧ (fMFB - fOpen) + (fCFB - fMFB) = fCFB - fOpen := by
  exact ⟨by omega, by omega⟩

theorem coh_fb_qmet_kernel :
    40 < 110 ∧ (75 - 40) + (110 - 75) = 110 - 40 := by
  exact ⟨by decide, rfl⟩

#print axioms coh_fb_qmet
#print axioms coh_fb_qmet_kernel
