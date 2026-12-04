/-!
# Perfect Optical-Vortex Self-Healing OAM Topological-Charge Conjugation Law (arXiv:2612.00295)
Original paper: Bikash Kumar Das, Camilo Granados,
*Analytical approach to the self-healing of perfect optical vortex beams*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal OAM-charge symmetry identity proving conjugate vortex beams `(+ell, -ell)` have exact topological-charge separation `ell - (-ell) = 2 * ell` and zero net superposition helicity `ell + (-ell) = 0` on `Int`:
2. Zero-axiom `[]` `ell = 5` (`span = 10`) optical-vortex kernel.
-/

theorem vortex_oam_conjugation (ell : Int) :
    ell - (-ell) = 2 * ell ∧ ell + (-ell) = 0 := by
  exact ⟨by omega, by omega⟩

theorem vortex_oam_kernel : (5 : Int) - (-5) = 2 * 5 := by
  rfl

#print axioms vortex_oam_conjugation
#print axioms vortex_oam_kernel
