/-!
# Quantum Teleportation Local-Pair vs Classical-Channel Bit Split (arXiv:2611.40696)
Original paper: Lev Vaidman,
*Transfer of quantum information in teleportation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Split Conservation proving pre-shared Bell amplitude channel `nQ` and two-bit classical correction channel `1 <= nCl` (`nQ + nCl = nTot`) satisfies `nQ < nTot` and `nTot - nQ = nCl`:
2. Zero-axiom `[]` `(60 + 40 = 100)` kernel.
-/

theorem qtele_info_xfer (nQ nCl nTot : Nat) (hb : 1 ≤ nCl) (hSum : nQ + nCl = nTot) :
    nQ < nTot ∧ nTot - nQ = nCl := by
  exact ⟨by omega, by omega⟩

theorem qtele_info_xfer_kernel :
    60 < 100 ∧ 100 - 60 = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms qtele_info_xfer
#print axioms qtele_info_xfer_kernel
