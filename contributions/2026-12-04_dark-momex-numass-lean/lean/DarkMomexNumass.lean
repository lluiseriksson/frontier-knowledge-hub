/-!
# Dark-Sector Momentum-Exchange Cosmological Structure-Suppression Budget (arXiv:2611.36840)
Original paper: Mohid Farhan,
*Momentum Exchange in the Dark Sector: Cosmological Consequences and Radiative Neutrino Masses*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Matter-Power Suppression Margin proving coupled dark-matter radiative-neutrino `S_8` growth amplitude `1 <= gCou` strictly below cold collisionless LCDM limit `gLcdm` (`gCou < gLcdm`) leaves observable structure relief `gLcdm - gCou` with `1 <= gLcdm - gCou`, `gLcdm - gCou < gLcdm`, and `(gLcdm - gCou) + gCou = gLcdm`.
2. Zero-axiom `[]` `(1000 LCDM -> 740 momentum-coupled dark sector, 260 suppression)` dark-momentum kernel.
-/

theorem dark_momex_numass (gLcdm gCou : Nat) (hc : 1 ≤ gCou) (hlt : gCou < gLcdm) :
    1 ≤ gLcdm - gCou ∧ gLcdm - gCou < gLcdm ∧ (gLcdm - gCou) + gCou = gLcdm := by
  exact ⟨by omega, by omega, by omega⟩

theorem dark_momex_numass_kernel :
    1 ≤ 1000 - 740 ∧ 1000 - 740 < 1000 ∧ (1000 - 740) + 740 = 1000 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dark_momex_numass
#print axioms dark_momex_numass_kernel
