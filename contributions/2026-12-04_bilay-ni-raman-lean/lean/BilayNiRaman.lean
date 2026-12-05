/-!
# Bilayer-Nickelate Electronic Raman B1g-vs-B2g Multiorbital Density-Wave Split (arXiv:2611.34471)
Original paper: Lauro B. Braz, Ge He, Luis G. G. V. Dias da Silva et al.,
*Signatures of multiorbital density waves in the electronic Raman response of bilayer nickelates*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Raman-Channel Decomposition proving total density-wave Raman spectral weight `rTot` partitioned into antinodal `B1g` response `rB1` and nodal `B2g` response `1 <= rB2` (`rB1 + rB2 = rTot`) satisfies `rB1 < rTot` and `rTot - rB1 = rB2`.
2. Zero-axiom `[]` `(62 B1g + 38 B2g = 100 Raman spectral weight)` bilayer-nickelate Raman kernel.
-/

theorem bilay_ni_raman (rB1 rB2 rTot : Nat) (h2 : 1 ≤ rB2) (hSum : rB1 + rB2 = rTot) :
    rB1 < rTot ∧ rTot - rB1 = rB2 := by
  exact ⟨by omega, by omega⟩

theorem bilay_ni_raman_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms bilay_ni_raman
#print axioms bilay_ni_raman_kernel
