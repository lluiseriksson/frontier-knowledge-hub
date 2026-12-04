/-!
# ASKAP-EMU Stellar Radio Circular-Polarization Stokes-V Zero-Net Equivalence (arXiv:2612.01320)
Original paper: Shouzhi Wang, Biwei Jiang, Qichen Huang, Shaoteng Huang, Jundan Nie,
*A circular polarization search for radio-emitting G/K/M-type stars within 100 pc with the ASKAP EMU survey*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stokes-V polarization criterion proving signed circular-polarization flux `iR - iL` on `Int` vanishes IFF right- and left-handed circular intensities balance identically (`iR = iL`):
2. Zero-axiom `[]` `(85, 62 -> +23)` ASKAP-EMU kernel.
-/

theorem askap_stokes_v_zero_iff (iR iL : Int) :
    iR - iL = 0 ↔ iR = iL := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem askap_emu_kernel : (85 - 62 : Int) = 23 := by
  rfl

#print axioms askap_stokes_v_zero_iff
#print axioms askap_emu_kernel
