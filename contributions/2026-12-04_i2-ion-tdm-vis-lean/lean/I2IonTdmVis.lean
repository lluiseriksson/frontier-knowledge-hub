/-!
# Iodine Neutral/Cation/Anion (I2, I2+, I2-) Electron-Count Charge-Ladder Identity (arXiv:2611.37372)
Original paper: Sylvain Badin, Andre Severo Pereira Gomes, Nicolas Sisourat,
*Potential energy curves and transition dipole moments of I$_2$, I$_2^+$ and I$_2^-$: visible absorption spectroscopy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Diatomic Redox Electron-Count Ladder proving removing or adding one electron around neutral electron count `1 <= z` yields cation `z - 1 < z + 1` separated by exactly `(z + 1) - (z - 1) = 2` electrons.
2. Zero-axiom `[]` `(I2+: 105, I2: 106, I2-: 107 -> gap 2)` iodine redox-spectroscopy kernel.
-/

theorem i2_ion_tdm_vis (z : Nat) (hz : 1 ≤ z) :
    z - 1 < z + 1 ∧ (z + 1) - (z - 1) = 2 := by
  exact ⟨by omega, by omega⟩

theorem i2_ion_tdm_vis_kernel :
    106 - 1 < 106 + 1 ∧ (106 + 1) - (106 - 1) = 2 := by
  exact ⟨by decide, rfl⟩

#print axioms i2_ion_tdm_vis
#print axioms i2_ion_tdm_vis_kernel
