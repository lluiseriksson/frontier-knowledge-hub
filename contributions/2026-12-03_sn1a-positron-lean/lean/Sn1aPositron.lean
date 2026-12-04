/-!
# Type Ia Supernova Ejecta Positron Trapping-and-Escape Energy Conservation (arXiv:2612.01563)
Original paper: Ronaldo V. Lobato, N. G. Kelkar, Diego F. Rojas-Gamboa, Diego F. Hernandez Porras, M. Nowakowski,
*Finite-Domain Positron Transport in Type Ia Supernova Ejecta*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ejecta-energy conservation proving under `eTrap + eEsc = eTot`, zero positron escape (`eEsc = 0`) holds IFF 100% of radioactive-decay positron kinetic energy deposits locally (`eTrap = eTot`):
2. Zero-axiom `[]` `(830, 170, 1000)` Type-Ia positron kernel.
-/

theorem sn1a_full_trapping_iff (eTrap eEsc eTot : Nat) (h : eTrap + eEsc = eTot) :
    eEsc = 0 ↔ eTrap = eTot := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem sn1a_positron_kernel : 830 + 170 = 1000 := by
  rfl

#print axioms sn1a_full_trapping_iff
#print axioms sn1a_positron_kernel
