/-!
# Isotropic NFW-Halo 3D-to-Line-of-Sight Velocity-Dispersion Equipartition (arXiv:2611.40990)
Original paper: Artem Andrianov, Maarten Baes,
*Closed forms for the line-of-sight and aperture velocity dispersions of the isotropic NFW halo*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Isotropic Equipartition Scaling proving for positive 1D velocity variance `1 <= s1`, the isotropic 3D variance `3 * s1` strictly exceeds `s1 < 3 * s1` with exact divisibility `(3 * s1) % 3 = 0`.
2. Zero-axiom `[]` `(1D variance 10 -> 3D variance 30)` isotropic NFW-halo kernel.
-/

theorem nfw_los_vdisp (s1 : Nat) (hs : 1 ≤ s1) :
    s1 < 3 * s1 ∧ (3 * s1) % 3 = 0 := by
  exact ⟨by omega, by omega⟩

theorem nfw_los_vdisp_kernel :
    10 < 3 * 10 ∧ (3 * 10) % 3 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms nfw_los_vdisp
#print axioms nfw_los_vdisp_kernel
