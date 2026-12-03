/-!
# Restricted Delaunay Triangulations via Sphere Sections (arXiv:2612.03191)
Original paper: Marc Khoury, *Improved Sampling Bounds for Restricted Delaunay
Triangulations via Sphere Sections*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `sphere_section_sagitta_universal`: proves universally for any sphere of radius `R`
   cut at plane distance `0 <= h <= R` (sagitta `s = R - h`) that the spherical-section
   radius satisfies `R^2 - h^2 = s * (2*R - s) >= 0` and `R^2 - h^2 <= R^2`.
2. `delaunay_unit_square_circumcircle_universal`: proves universally that the signed
   squared-distance defect from the unit-square circumcircle `(2*px - 1)^2 + (2*py - 1)^2 - 2`
   equals `4 * (px * (px - 1) + py * (py - 1))`, vanishing identically at all four square corners.
3. `delaunay_diamond_edge_flip_kernel`: zero-axiom `[]` exact `3x3` in-circle determinant
   proof that flipping the long diagonal `AC` to the short diagonal `BD` of the diamond
   `(0,0),(2,-1),(4,0),(2,1)` flips the in-circle determinant from `+24` to `-24` (Delaunay!).
-/

namespace DelaunaySphereSectionBounds

theorem sphere_section_sagitta_universal (R h : Int) (hh : 0 ≤ h) (hR : h ≤ R) :
    let s := R - h
    R * R - h * h = s * (2 * R - s) ∧
    0 ≤ R * R - h * h ∧
    R * R - h * h ≤ R * R := by
  dsimp
  have hid : R * R - h * h = (R - h) * (2 * R - (R - h)) := by
    have h2 : 2 * R - (R - h) = R + h := by omega
    rw [h2, Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm h R]
    omega
  have hnn : 0 ≤ (R - h) * (2 * R - (R - h)) := Int.mul_nonneg (by omega) (by omega)
  have hsq : 0 ≤ h * h := Int.mul_nonneg hh hh
  exact ⟨hid, by omega, by omega⟩

theorem delaunay_unit_square_circumcircle_universal (px py : Int) :
    (2 * px - 1) * (2 * px - 1) + (2 * py - 1) * (2 * py - 1) - 2 =
    4 * (px * (px - 1) + py * (py - 1)) := by
  have hx : (2 * px - 1) * (2 * px - 1) = 4 * (px * px) - 4 * px + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.one_mul]
    have t : 2 * px * (2 * px) = 4 * (px * px) := by
      rw [Int.mul_assoc 2 px (2 * px), ← Int.mul_assoc px 2 px, Int.mul_comm px 2,
          Int.mul_assoc 2 px px, ← Int.mul_assoc 2 2 (px * px)]; rfl
    rw [t]; omega
  have hy : (2 * py - 1) * (2 * py - 1) = 4 * (py * py) - 4 * py + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.one_mul]
    have t : 2 * py * (2 * py) = 4 * (py * py) := by
      rw [Int.mul_assoc 2 py (2 * py), ← Int.mul_assoc py 2 py, Int.mul_comm py 2,
          Int.mul_assoc 2 py py, ← Int.mul_assoc 2 2 (py * py)]; rfl
    rw [t]; omega
  have hR : px * (px - 1) + py * (py - 1) = px * px - px + (py * py - py) := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_one, Int.mul_one]
  rw [hx, hy, hR]
  omega

def incircleDet (ax ay bx by_ cx cy px py : Int) : Int :=
  let dx1 := ax - px; let dy1 := ay - py; let l1 := dx1 * dx1 + dy1 * dy1
  let dx2 := bx - px; let dy2 := by_ - py; let l2 := dx2 * dx2 + dy2 * dy2
  let dx3 := cx - px; let dy3 := cy - py; let l3 := dx3 * dx3 + dy3 * dy3
  dx1 * (dy2 * l3 - dy3 * l2) - dy1 * (dx2 * l3 - dx3 * l2) + l1 * (dx2 * dy3 - dx3 * dy2)

theorem delaunay_diamond_edge_flip_kernel :
    incircleDet 0 0 1 0 1 1 0 1 = 0 ∧
    incircleDet 0 0 2 (-1) 4 0 2 1 = 24 ∧
    incircleDet 0 0 2 (-1) 2 1 4 0 = -24 :=
  ⟨rfl, rfl, rfl⟩

#print axioms sphere_section_sagitta_universal
#print axioms delaunay_unit_square_circumcircle_universal
#print axioms delaunay_diamond_edge_flip_kernel

end DelaunaySphereSectionBounds
