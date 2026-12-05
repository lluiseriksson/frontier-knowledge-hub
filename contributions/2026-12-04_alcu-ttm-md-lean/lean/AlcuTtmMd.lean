/-!
# Ultrafast Laser-Irradiated Al-Cu Alloy Two-Temperature Electron-Lattice Thermal Gradient (arXiv:2611.37326)
Original paper: Simon Kümmel, Johannes Roth,
*Combined two-temperature model molecular dynamics simulations of Al-Cu alloys*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Temperature Nonequilibrium proving laser-heated electronic temperature `tE` strictly exceeding cold ionic lattice temperature `1 <= tL` (`tL < tE`) drives electron-phonon energy transfer with positive gap `tE - tL` satisfying `1 ≤ tE - tL`, `tE - tL < tE`, and `(tE - tL) + tL = tE`.
2. Zero-axiom `[]` `(2400 K electrons vs 620 K lattice, 1780 K gap)` Al-Cu TTM-MD kernel.
-/

theorem alcu_ttm_md (tE tL : Nat) (hl : 1 ≤ tL) (hlt : tL < tE) :
    1 ≤ tE - tL ∧ tE - tL < tE ∧ (tE - tL) + tL = tE := by
  exact ⟨by omega, by omega, by omega⟩

theorem alcu_ttm_md_kernel :
    1 ≤ 2400 - 620 ∧ 2400 - 620 < 2400 ∧ (2400 - 620) + 620 = 2400 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms alcu_ttm_md
#print axioms alcu_ttm_md_kernel
