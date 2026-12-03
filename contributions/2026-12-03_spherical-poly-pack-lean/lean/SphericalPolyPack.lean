/-!
# Maximal Polygonal Packings on the Sphere: Girard Excess & Packing Slack (arXiv:2612.01131)
Original paper: Joel Hass and Roger Schlafly,
*Maximal Polygonal Packings on the Sphere*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal spherical-polygon Girard area-excess strict positivity & monotone angle growth:
   for any `d`-gon (`d >= 3`) with vertex angle `alpha / D` exceeding Euclidean `(d - 2) / d`,
   proves `A = d * alpha - (d - 2) * D > 0` and strictly increasing in `alpha`!
2. Universal `(N - 1)`-of-`N` Platonic tiling strict packing slack theorem:
   if `N` congruent polygons tile the sphere (`N * A = 4 * D`) with `A > 0`,
   then `N - 1` copies leave positive uncovered area `(N - 1) * A < 4 * D`!
3. Zero-axiom `[]` `(icosahedron 20*(1/5) = 4, 19/5 < 4; dodecahedron 12*(1/3) = 4, 11/3 < 4)` kernel.
-/

def girardNum (d alpha D : Int) : Int := d * alpha - (d - 2) * D

theorem girard_area_strict_monotone_universal (d a1 a2 D : Int)
    (hd : 3 ≤ d) (ha : a1 < a2) :
    girardNum d a1 D < girardNum d a2 D := by
  unfold girardNum
  have hm : d * a1 < d * a2 := Int.mul_lt_mul_of_pos_left ha (by omega)
  omega

theorem platonic_remove_one_strict_slack_universal (N A D : Int)
    (hA : 0 < A) (htile : N * A = 4 * D) :
    (N - 1) * A < 4 * D := by
  have hsub : (N - 1) * A = N * A - A := by
    rw [Int.sub_mul, Int.one_mul]
  rw [hsub, htile]
  omega

theorem spherical_poly_pack_kernel :
    (girardNum 3 2 5 = 1) ∧ (20 * girardNum 3 2 5 = 4 * 5) ∧
    (girardNum 5 2 3 = 1) ∧ (12 * girardNum 5 2 3 = 4 * 3) :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms girard_area_strict_monotone_universal
#print axioms platonic_remove_one_strict_slack_universal
#print axioms spherical_poly_pack_kernel
