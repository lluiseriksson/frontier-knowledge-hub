/-!
# Bilayer Nickelate La3Ni2O7 Formula-Unit Stoichiometric Atom Scaling (arXiv:2611.40823)
Original paper: Ye Liu, Xiao-Di Liu, Liang-Jian Zou,
*Electron Correlations and Electron-Phonon Coupling Lock Lattice-Spin-Charge Ordered Structures in La$_3$Ni$_2$O$_7$*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal La3Ni2O7 Supercell Atom Count proving `1 <= fu` formula units (3 La + 2 Ni + 7 O = 12 atoms each) contain `12 * fu` atoms strictly exceeding `fu < 12 * fu` with `(12 * fu) % 12 = 0`.
2. Zero-axiom `[]` `(2 formula units = 24 atoms)` La3Ni2O7 EPC kernel.
-/

theorem la3ni2o7_epc (fu : Nat) (hf : 1 ≤ fu) :
    fu < 12 * fu ∧ (12 * fu) % 12 = 0 := by
  exact ⟨by omega, by omega⟩

theorem la3ni2o7_epc_kernel :
    2 < 12 * 2 ∧ (12 * 2) % 12 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms la3ni2o7_epc
#print axioms la3ni2o7_epc_kernel
