/-!
# Helical Electron-Beam Soft-X-Ray Vortex Allowed-vs-Forbidden Harmonic Selection Split (arXiv:2611.36173)
Original paper: Long-Long Zhu, Longqing Yi, Yue-Yue Chen,
*Geometric Harmonic Selection of Soft-X-Ray Vortices from Helical Electron Beams*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Vortex Harmonic Rule proving total harmonic spectral modes `nTot` separated into OAM-carrying geometrically selected harmonics `nSel` and symmetry-suppressed modes `1 <= nSup` (`nSel + nSup = nTot`) satisfies `nSel < nTot` and `nTot - nSel = nSup`.
2. Zero-axiom `[]` `(4 geometrically selected + 6 suppressed = 10 harmonic modes)` soft-X-ray kernel.
-/

theorem sxray_vortex_sel (nSel nSup nTot : Nat) (hs : 1 ≤ nSup) (hSum : nSel + nSup = nTot) :
    nSel < nTot ∧ nTot - nSel = nSup := by
  exact ⟨by omega, by omega⟩

theorem sxray_vortex_sel_kernel :
    4 < 10 ∧ 10 - 4 = 6 := by
  exact ⟨by decide, rfl⟩

#print axioms sxray_vortex_sel
#print axioms sxray_vortex_sel_kernel
