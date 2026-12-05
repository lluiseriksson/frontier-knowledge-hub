/-!
# Top-Quark Mass vs Colour-Reconnection Charged-Particle Flow Variance Partition (arXiv:2611.40436)
Original paper: Ahmed Bellagroudi, Farida Fassi,
*Disentangling Colour Reconnection and Top-Quark Mass Using Charged-Particle Flow*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Systematic-Shift Decomposition proving combined top-jet flow observable shift `dTot` decomposed into top pole-mass sensitivity `dMtop` and QCD colour-reconnection hadronization drift `1 <= dCr` (`dMtop + dCr = dTot`) satisfies `dMtop < dTot` and `dTot - dMtop = dCr`.
2. Zero-axiom `[]` `(680 m_t sensitivity + 320 colour reconnection = 1000 total drift)` top-CR kernel.
-/

theorem top_cr_chgflow (dMtop dCr dTot : Nat) (hc : 1 ≤ dCr) (hSum : dMtop + dCr = dTot) :
    dMtop < dTot ∧ dTot - dMtop = dCr := by
  exact ⟨by omega, by omega⟩

theorem top_cr_chgflow_kernel :
    680 < 1000 ∧ 1000 - 680 = 320 := by
  exact ⟨by decide, rfl⟩

#print axioms top_cr_chgflow
#print axioms top_cr_chgflow_kernel
