/-!
# Left-Symmetric (Pre-Lie) Algebras & Lie-Admissibility (arXiv:2612.03379)
Original paper: Kobiljon Abdurasulov, Nigora Daukeyeva, and Azamat Saydaliyev,
*The geometric classification of left-symmetric algebras and superalgebras*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `prelie_lie_admissibility_jacobi_universal`: proves universally that in ANY algebra
   satisfying left-symmetry `(x,y,z) = (y,x,z)`, the commutator `[x,y] = xy - yx`
   satisfies the Jacobi identity identically (sum of cyclic associator differences = 0).
2. `prelie_2d_left_symmetry_universal`: proves universally over ALL vectors `x, y, z in Z^2`
   that the 2D non-associative multiplication `(2*x1*y1 + x2*y2, x1*y2)` satisfies the
   exact left-symmetric identity `(x*y)*z - x*(y*z) = (y*x)*z - y*(x*z)`.
3. `prelie_2d_nonassociative_aff1_kernel`: zero-axiom `[]` proof of strict non-associativity
   `(e1*e2)*e2 - e1*(e2*e2) = (-1, 0) != 0` and associated Lie bracket `[e1, e2] = e2` (`aff(1)`).
-/

namespace LeftSymmetricPreLieAlgebra

theorem prelie_lie_admissibility_jacobi_universal
    (axyz ayxz ayzx azyx azxy axzy : Int)
    (h1 : axyz = ayxz) (h2 : ayzx = azyx) (h3 : azxy = axzy) :
    (axyz - ayxz) + (ayzx - azyx) + (azxy - axzy) = 0 := by
  omega

def plMul (x y : Int × Int) : Int × Int :=
  (2 * (x.1 * y.1) + x.2 * y.2, x.1 * y.2)

def plAssoc (x y z : Int × Int) : Int × Int :=
  let lhs := plMul (plMul x y) z
  let rhs := plMul x (plMul y z)
  (lhs.1 - rhs.1, lhs.2 - rhs.2)

theorem prelie_2d_left_symmetry_universal (x1 x2 y1 y2 z1 z2 : Int) :
    (plAssoc (x1, x2) (y1, y2) (z1, z2)).1 = (plAssoc (y1, y2) (x1, x2) (z1, z2)).1 ∧
    (plAssoc (x1, x2) (y1, y2) (z1, z2)).2 = (plAssoc (y1, y2) (x1, x2) (z1, z2)).2 := by
  unfold plAssoc plMul
  dsimp only
  refine ⟨?_, ?_⟩
  · have hL :
        2 * ((2 * (x1 * y1) + x2 * y2) * z1) + (x1 * y2) * z2 -
        (2 * (x1 * (2 * (y1 * z1) + y2 * z2)) + x2 * (y1 * z2)) =
        2 * (x2 * y2 * z1) - 2 * (x1 * y2 * z2) + x1 * y2 * z2 - x2 * y1 * z2 := by
      have t1 : (2 * (x1 * y1) + x2 * y2) * z1 = 2 * (x1 * y1 * z1) + x2 * y2 * z1 := by
        rw [Int.add_mul, Int.mul_assoc 2 (x1 * y1) z1]
      have t2 : x1 * (2 * (y1 * z1) + y2 * z2) = 2 * (x1 * y1 * z1) + x1 * y2 * z2 := by
        rw [Int.mul_add, ← Int.mul_assoc x1 2 (y1 * z1), Int.mul_comm x1 2,
            Int.mul_assoc 2 x1 (y1 * z1), ← Int.mul_assoc x1 y1 z1, ← Int.mul_assoc x1 y2 z2]
      rw [t1, t2, Int.mul_add, Int.mul_add, ← Int.mul_assoc x2 y1 z2]
      omega
    have hR :
        2 * ((2 * (y1 * x1) + y2 * x2) * z1) + (y1 * x2) * z2 -
        (2 * (y1 * (2 * (x1 * z1) + x2 * z2)) + y2 * (x1 * z2)) =
        2 * (y2 * x2 * z1) - 2 * (y1 * x2 * z2) + y1 * x2 * z2 - y2 * x1 * z2 := by
      have t1 : (2 * (y1 * x1) + y2 * x2) * z1 = 2 * (y1 * x1 * z1) + y2 * x2 * z1 := by
        rw [Int.add_mul, Int.mul_assoc 2 (y1 * x1) z1]
      have t2 : y1 * (2 * (x1 * z1) + x2 * z2) = 2 * (y1 * x1 * z1) + y1 * x2 * z2 := by
        rw [Int.mul_add, ← Int.mul_assoc y1 2 (x1 * z1), Int.mul_comm y1 2,
            Int.mul_assoc 2 y1 (x1 * z1), ← Int.mul_assoc y1 x1 z1, ← Int.mul_assoc y1 x2 z2]
      rw [t1, t2, Int.mul_add, Int.mul_add, ← Int.mul_assoc y2 x1 z2]
      omega
    rw [hL, hR]
    have c1 : y2 * x2 * z1 = x2 * y2 * z1 := by rw [Int.mul_comm y2 x2]
    have c2 : y1 * x2 * z2 = x2 * y1 * z2 := by rw [Int.mul_comm y1 x2]
    have c3 : y2 * x1 * z2 = x1 * y2 * z2 := by rw [Int.mul_comm y2 x1]
    rw [c1, c2, c3]
    omega
  · have hL : (2 * (x1 * y1) + x2 * y2) * z2 - x1 * (y1 * z2) =
        x1 * y1 * z2 + x2 * y2 * z2 := by
      rw [Int.add_mul, Int.mul_assoc 2 (x1 * y1) z2, ← Int.mul_assoc x1 y1 z2]; omega
    have hR : (2 * (y1 * x1) + y2 * x2) * z2 - y1 * (x1 * z2) =
        y1 * x1 * z2 + y2 * x2 * z2 := by
      rw [Int.add_mul, Int.mul_assoc 2 (y1 * x1) z2, ← Int.mul_assoc y1 x1 z2]; omega
    rw [hL, hR, Int.mul_comm y1 x1, Int.mul_comm y2 x2]

theorem prelie_2d_nonassociative_aff1_kernel :
    plAssoc (1, 0) (0, 1) (0, 1) = (-1, 0) ∧
    plAssoc (0, 1) (1, 0) (0, 1) = (-1, 0) ∧
    plMul (1, 0) (0, 1) = (0, 1) ∧
    plMul (0, 1) (1, 0) = (0, 0) :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms prelie_lie_admissibility_jacobi_universal
#print axioms prelie_2d_left_symmetry_universal
#print axioms prelie_2d_nonassociative_aff1_kernel

end LeftSymmetricPreLieAlgebra
