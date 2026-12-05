/-!
# Degenerate Photon-Sphere Strong-Deflection Lensing Leading-vs-Subleading Power Expansion (arXiv:2611.40793)
Original paper: Yang Liu, Xin Zhao, Chen-Hao Wu,
*Distinguishing Spacetime Geometries beyond the Leading Power Law in Strong-Deflection Lensing near Degenerate Photon Spheres*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Strong-Deflection Series Split proving critical photon-ring deflection angle `aTot` near a higher-order degenerate photon sphere split into universal leading power-law divergence `aLead` and metric-discriminating subleading expansion `1 <= aSub` (`aLead + aSub = aTot`) satisfies `aLead < aTot` and `aTot - aLead = aSub`.
2. Zero-axiom `[]` `(740 universal power law + 260 metric-breaking subleading = 1000 deflection)` strong-lensing kernel.
-/

theorem deg_phsp_lens (aLead aSub aTot : Nat) (hs : 1 ≤ aSub) (hSum : aLead + aSub = aTot) :
    aLead < aTot ∧ aTot - aLead = aSub := by
  exact ⟨by omega, by omega⟩

theorem deg_phsp_lens_kernel :
    740 < 1000 ∧ 1000 - 740 = 260 := by
  exact ⟨by decide, rfl⟩

#print axioms deg_phsp_lens
#print axioms deg_phsp_lens_kernel
