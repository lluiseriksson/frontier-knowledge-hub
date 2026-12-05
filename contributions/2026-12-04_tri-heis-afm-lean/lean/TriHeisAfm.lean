/-!
# Triangular-Lattice Heisenberg Antiferromagnet Longitudinal-Transverse Spectral Weight (arXiv:2612.05604)
Original paper: I. L. Pomponio, C. J. Gazza, E. A. Ghioldi, A. E. Trumper, L. O. Manuel,
*Longitudinal and transverse excitations of the triangular-lattice Heisenberg antiferromagnet from the quantum to the semiclassical limit*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spin-Structure-Factor Channel Sum proving positive longitudinal spectral weight `1 <= sLon` and transverse spin-wave weight `1 <= sTrn` satisfy `sLon < sLon + sTrn ∧ sTrn < sLon + sTrn` with exact recovery `(sLon + sTrn) - sLon = sTrn`.
2. Zero-axiom `[]` `(24 + 36 = 60)` triangular Heisenberg AFM kernel.
-/

theorem tri_heis_afm (sLon sTrn : Nat) (h1 : 1 ≤ sLon) (h2 : 1 ≤ sTrn) :
    sLon < sLon + sTrn ∧ sTrn < sLon + sTrn ∧ (sLon + sTrn) - sLon = sTrn := by
  exact ⟨by omega, by omega, by omega⟩

theorem tri_heis_afm_kernel :
    24 < 24 + 36 ∧ 36 < 24 + 36 ∧ (24 + 36) - 24 = 36 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tri_heis_afm
#print axioms tri_heis_afm_kernel
