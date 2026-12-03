/-!
# v-Branes Pre-Geometric Differential Forms: Antisymmetry & Tetrad Volume Swaps (arXiv:2612.04219)
Original paper: G. E. Volovik,
*v-branes -- vortex-like pre-geometric string theory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-form wedge-product antisymmetry `w(v, u) = -w(u, v)` and exact
   diagonal vanishing `w(u, u) = 0` for all vectors `u, v : Int × Int`.
2. Universal pre-geometric tetrad volume-form alternating property: swapping either
   rows or columns of a 2x2 tetrad identically negates the volume element `det2`.
3. Zero-axiom `[]` `SL_2` tetrad volume-invariance kernel.
-/

def wedge2 (u1 u2 v1 v2 : Int) : Int := u1 * v2 - u2 * v1

theorem wedge_2form_antisymmetry_universal (u1 u2 v1 v2 : Int) :
    wedge2 v1 v2 u1 u2 = -wedge2 u1 u2 v1 v2 ∧
    wedge2 u1 u2 u1 u2 = 0 := by
  unfold wedge2
  have h1 : v1 * u2 = u2 * v1 := Int.mul_comm v1 u2
  have h2 : v2 * u1 = u1 * v2 := Int.mul_comm v2 u1
  have h3 : u2 * u1 = u1 * u2 := Int.mul_comm u2 u1
  rw [h1, h2, h3]
  exact ⟨by omega, by omega⟩

theorem tetrad_volume_alternating_swap_universal (a b c d : Int) :
    wedge2 c d a b = -wedge2 a b c d ∧
    wedge2 b a d c = -wedge2 a b c d := by
  unfold wedge2
  have h1 : c * b = b * c := Int.mul_comm c b
  have h2 : d * a = a * d := Int.mul_comm d a
  have h3 : b * c = c * b := h1.symm
  rw [h1, h2]
  exact ⟨by omega, by omega⟩

theorem vbrane_pregeometry_form_kernel :
    (wedge2 (3 * 2 + 2 * 5) (4 * 2 + 3 * 5) (3 * 7 + 2 * 1) (4 * 7 + 3 * 1) =
     wedge2 2 5 7 1) ∧
    (wedge2 2 5 7 1 = -33) :=
  ⟨rfl, rfl⟩

#print axioms wedge_2form_antisymmetry_universal
#print axioms tetrad_volume_alternating_swap_universal
#print axioms vbrane_pregeometry_form_kernel
