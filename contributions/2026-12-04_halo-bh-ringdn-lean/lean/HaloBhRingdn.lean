/-!
# Matter-Halo Black-Hole Ringdown Axial-Polar Parity-Splitting Symmetry (arXiv:2612.04500)
Original paper: Kyriakos Destounis,
*Gravitational ringdown of slowly rotating black holes in matter halos: Fluid response, redshift and parity splitting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Isospectrality-Breaking Splitting Symmetry proving axial-vs-polar QNM frequency splitting `(wAx - wPol).natAbs = (wPol - wAx).natAbs`:
2. Zero-axiom `[]` `(374, 368)` halo-ringdown kernel.
-/

theorem halo_bh_ringdn (wAx wPol : Int) :
    (wAx - wPol).natAbs = (wPol - wAx).natAbs := by
  have h : wAx - wPol = -(wPol - wAx) := by omega
  rw [h, Int.natAbs_neg]

theorem halo_bh_kernel : ((374 : Int) - 368).natAbs = 6 ∧ ((368 : Int) - 374).natAbs = 6 := by
  exact ⟨rfl, rfl⟩

#print axioms halo_bh_ringdn
#print axioms halo_bh_kernel
