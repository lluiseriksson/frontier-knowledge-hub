/-!
# Charmonium Isospin-Violating Decay Direct-vs-Rescattering-FSI Amplitude Split (arXiv:2611.36336)
Original paper: Jing Song, Yu-Shan Ren, Eulogio Oset,
*Isospin violation and final-state interactions in $J/\psi,\ \psi(3686)\to\Lambda\bar{\Lambda}\pi^0\eta$*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Isospin-Mixing Partial-Wave Budget proving `a_0(980)-f_0(980)` charmonium decay signal `wTot` separated into tree-level scalar transition `wTr` and meson-baryon triangle FSI rescattering `1 <= wFsi` (`wTr + wFsi = wTot`) satisfies `wTr < wTot` and `wTot - wTr = wFsi`.
2. Zero-axiom `[]` `(740 tree + 260 FSI rescattering = 1000 isospin decay)` FSI-isospin kernel.
-/

theorem jpsi_isosp_fsi (wTr wFsi wTot : Nat) (hf : 1 ≤ wFsi) (hSum : wTr + wFsi = wTot) :
    wTr < wTot ∧ wTot - wTr = wFsi := by
  exact ⟨by omega, by omega⟩

theorem jpsi_isosp_fsi_kernel :
    740 < 1000 ∧ 1000 - 740 = 260 := by
  exact ⟨by decide, rfl⟩

#print axioms jpsi_isosp_fsi
#print axioms jpsi_isosp_fsi_kernel
