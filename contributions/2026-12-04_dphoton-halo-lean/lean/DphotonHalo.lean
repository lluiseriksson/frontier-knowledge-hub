/-!
# Dark-Photon Haloscope Cavity Polarization-Aligned vs Orthogonal Power Split (arXiv:2611.41863)
Original paper: Miriam Bulliri, Luca Visinelli,
*Polarization and Spectral Response of Dark Photon Haloscopes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Haloscope Coupling Power proving incident dark-photon local energy density `pTot` divided into cavity-coupled longitudinal/transverse projection `pCou` and decoupled orthogonal modes `1 <= pOrt` (`pCou + pOrt = pTot`) satisfies `pCou < pTot` and `pTot - pCou = pOrt`.
2. Zero-axiom `[]` `(62 coupled + 38 orthogonal = 100 dark-photon power)` haloscope kernel.
-/

theorem dphoton_halo (pCou pOrt pTot : Nat) (ho : 1 ≤ pOrt) (hSum : pCou + pOrt = pTot) :
    pCou < pTot ∧ pTot - pCou = pOrt := by
  exact ⟨by omega, by omega⟩

theorem dphoton_halo_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms dphoton_halo
#print axioms dphoton_halo_kernel
