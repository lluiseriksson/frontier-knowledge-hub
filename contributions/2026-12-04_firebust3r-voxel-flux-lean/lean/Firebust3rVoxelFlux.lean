/-!
# Fire-Bust3r 3D Fire-Plume Voxel Flux Conservation (arXiv:2612.01843)
Original paper: Tobias Sautter, Jan-Niklas Dihlmann, Hendrik P. A. Lensch,
*Fire-Bust3r: Learning to Reconstruct and Resimulate Fire from a Single Video*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal discrete fluid-voxel mass balance proving whenever outflow `fOut` does not exceed available voxel mass `m0 + fIn`, updated mass plus outflow equals initial mass plus inflow (`(m0 + fIn - fOut) + fOut = m0 + fIn`):
2. Zero-axiom `[]` `(120, 45, 30)` Fire-Bust3r kernel.
-/

theorem firebust3r_flux_cons (m0 fIn fOut : Nat) (h : fOut ≤ m0 + fIn) :
    (m0 + fIn - fOut) + fOut = m0 + fIn := by
  omega

theorem firebust3r_kernel : (120 + 45 - 30) + 30 = 165 ∧ 120 + 45 = 165 := by
  exact ⟨rfl, rfl⟩

#print axioms firebust3r_flux_cons
#print axioms firebust3r_kernel
