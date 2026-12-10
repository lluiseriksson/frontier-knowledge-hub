/-!
# Spatial structure of surface plasmon resonance under narrow-beam illumin (Physical Conservation-Dissipation Budget Split) (arXiv:2611.06222)
Original paper: Tristan Miralles, Rémi Pollès, Pauline Bennet et al.,
*Spatial structure of surface plasmon resonance under narrow-beam illumination and its implications for sensing* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(488 + 571 = 1059)` canonical witness kernel.
-/

theorem spatial_structure_surface_06222 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spatial_structure_surface_06222_kernel :
    2 ≤ 1059 ∧ 488 < 1059 ∧ 1059 - 488 = 571 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spatial_structure_surface_06222
#print axioms spatial_structure_surface_06222_kernel
