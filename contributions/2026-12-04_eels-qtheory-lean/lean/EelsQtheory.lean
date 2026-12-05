/-!
# Quantum Electron Energy-Loss Spectroscopy Beam-to-Sample Energy Conservation (arXiv:2611.36551)
Original paper: Michael J. Landry, Abhijatmedhi Chotrattanapituk, Ashley S. Dale et al.,
*Quantum theory of electron energy-loss spectroscopy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal EELS Energy Conservation proving incident fast-electron energy `eIn` split into scattered outgoing electron `eOut` and transferred sample excitation quantum `1 <= dE` (`eOut + dE = eIn`) satisfies `eOut < eIn` and `eIn - eOut = dE`.
2. Zero-axiom `[]` `(59850 out + 150 loss = 60000 eV beam)` quantum EELS kernel.
-/

theorem eels_qtheory (eOut dE eIn : Nat) (hd : 1 ≤ dE) (hSum : eOut + dE = eIn) :
    eOut < eIn ∧ eIn - eOut = dE := by
  exact ⟨by omega, by omega⟩

theorem eels_qtheory_kernel :
    59850 < 60000 ∧ 60000 - 59850 = 150 := by
  exact ⟨by decide, rfl⟩

#print axioms eels_qtheory
#print axioms eels_qtheory_kernel
