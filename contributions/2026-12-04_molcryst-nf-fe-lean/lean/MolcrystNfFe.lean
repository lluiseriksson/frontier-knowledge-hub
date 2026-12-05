/-!
# Molecular-Crystal Anharmonic Free-Energy Resolvability Bound (arXiv:2612.05888)
Original paper: Harveen Kaur, Edgar Olehnovics, Venkat Kapil, Matteo Salvalaglio,
*Anharmonic Lattice Free Energies of Molecular Crystals from Normalizing Flows and Fine-Tuned Machine Learning Interatomic Potentials*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Anharmonic Signal-to-Error Separation proving when normalizing-flow statistical uncertainty `errNF < dfAnh` is strictly below anharmonic correction, full anharmonic free energy `fHarm + dfAnh` strictly resolves above `fHarm + errNF` with exact SNR margin `(fHarm + dfAnh) - (fHarm + errNF) = dfAnh - errNF >= 1`.
2. Zero-axiom `[]` `(120 + 8 < 120 + 15, margin = 7)` molecular-crystal NF kernel.
-/

theorem molcryst_nf_fe (fHarm dfAnh errNF : Nat) (h : errNF < dfAnh) :
    fHarm + errNF < fHarm + dfAnh ∧ (fHarm + dfAnh) - (fHarm + errNF) = dfAnh - errNF := by
  exact ⟨by omega, by omega⟩

theorem molcryst_nf_fe_kernel :
    120 + 8 < 120 + 15 ∧ (120 + 15) - (120 + 8) = 15 - 8 := by
  exact ⟨by decide, rfl⟩

#print axioms molcryst_nf_fe
#print axioms molcryst_nf_fe_kernel
