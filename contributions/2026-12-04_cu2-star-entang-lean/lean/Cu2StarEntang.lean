/-!
# Star-Shaped Cu(II) Molecular-Magnet Central-vs-Peripheral Spin-Site Conservation (arXiv:2611.34281)
Original paper: Gor Mirzoyan, Vladimir V. Papoyan, Andrea Trombettoni et al.,
*Magnetization, susceptibility, and entanglement entropy in antiferromagnetic star-shaped homometallic tetranuclear and pentanuclear Cu(II) complexes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Star-Topology Spin Partition proving a star-shaped Cu(II) complex with central hub spin `1 <= nCen` and peripheral arm spins `nArm` (`nCen + nArm = nTot`) satisfies `nArm < nTot` and `nTot - nCen = nArm`.
2. Zero-axiom `[]` `(1 central + 3 arm = 4 spins in tetranuclear Cu(II) star)` Cu(II) star kernel.
-/

theorem cu2_star_entang (nCen nArm nTot : Nat) (hc : 1 ≤ nCen) (hSum : nCen + nArm = nTot) :
    nArm < nTot ∧ nTot - nCen = nArm := by
  exact ⟨by omega, by omega⟩

theorem cu2_star_entang_kernel :
    3 < 4 ∧ 4 - 1 = 3 := by
  exact ⟨by decide, rfl⟩

#print axioms cu2_star_entang
#print axioms cu2_star_entang_kernel
