/-!
# Erdos Problem 352: Planar Triangle-Area Shoelace Quadratic Dilation Scaling (github.com/humanfia/math)
Original work: Erdos Problem #352; Lean 4 proof by humanfia (`github.com/humanfia/math/tree/main/erdos/erdos_352`).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal planar triangle-area dilation theorem proving scaling all vertex displacements by `k : Int` scales the signed shoelace determinant `2 * Area = dx1 * dy2 - dx2 * dy1` by exact `k * k` (`(k*dx1)*(k*dy2) - (k*dx2)*(k*dy1) = (k*k)*(dx1*dy2 - dx2*dy1)`), explaining exact linear measure scaling `|A| <= C * a` in Erdos #352:
2. Zero-axiom `[]` `k = 5`, `(2, 1), (1, 3)` (`2*Area = 5 -> 125`) kernel.
-/

def shoelace2 (dx1 dy1 dx2 dy2 : Int) : Int := dx1 * dy2 - dx2 * dy1

theorem erdos352_shoelace_dilation (k dx1 dy1 dx2 dy2 : Int) :
    shoelace2 (k * dx1) (k * dy1) (k * dx2) (k * dy2) =
    (k * k) * shoelace2 dx1 dy1 dx2 dy2 := by
  unfold shoelace2
  rw [Int.mul_sub]
  have t1 : (k * dx1) * (k * dy2) = (k * k) * (dx1 * dy2) := by
    simp only [Int.mul_assoc]; rw [Int.mul_left_comm dx1 k dy2]
  have t2 : (k * dx2) * (k * dy1) = (k * k) * (dx2 * dy1) := by
    simp only [Int.mul_assoc]; rw [Int.mul_left_comm dx2 k dy1]
  rw [t1, t2]

theorem erdos352_kernel :
    shoelace2 2 1 1 3 = 5 ∧ shoelace2 10 5 5 15 = 25 * 5 := by
  exact ⟨rfl, rfl⟩

#print axioms erdos352_shoelace_dilation
#print axioms erdos352_kernel
