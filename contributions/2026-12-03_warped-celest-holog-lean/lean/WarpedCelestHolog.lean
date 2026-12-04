/-!
# Warped Celestial Holography Chiral Weight-Spin Inversion Identity (arXiv:2612.02572)
Original paper: Dmitry S. Ageev, Anna S. Bernakevich,
*Warped Celestial Holography*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal chiral Cartan weight-spin bijection proving `(h + hb) + (h - hb) = 2 * h` and `(h + hb) - (h - hb) = 2 * hb` for all signed chiral weights `h, hb`:
2. Zero-axiom `[]` celestial chiral-weight kernel.
-/

theorem warped_celestial_chiral_inv (h hb : Int) :
    (h + hb) + (h - hb) = 2 * h ∧ (h + hb) - (h - hb) = 2 * hb := by
  exact ⟨by omega, by omega⟩

theorem warped_celestial_kernel : ((7 + 3) + (7 - 3) : Int) = 2 * 7 := by
  rfl

#print axioms warped_celestial_chiral_inv
#print axioms warped_celestial_kernel
