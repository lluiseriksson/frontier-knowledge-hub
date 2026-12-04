/-!
# Homographic Planar Capture Navigation 2D-Affine Determinant Multiplicativity (arXiv:2612.04993)
Original paper: Dominik Kroupa, Marek Vasko, Adam Herout,
*Homographic Navigation: Learning to Guide Planar Capture from a Single Reference Image*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Planar-Jacobian Scaling Multiplicativity proving scaling a 2x2 planar Jacobian `(a, b, c, d)` by integer factor `k` scales signed area determinant by `k * k`: `(k*a)*(k*d) - (k*b)*(k*c) = (k*k) * (a*d - b*c)`:
2. Zero-axiom `[]` `((2,1,1,3), (4,1,2,2))` planar-homography determinant kernel.
-/

def det2 (a b c d : Int) : Int := a * d - b * c

private theorem mul_pair_comm (k x y : Int) : (k * x) * (k * y) = (k * k) * (x * y) := by
  rw [Int.mul_assoc, Int.mul_left_comm x k y, ← Int.mul_assoc]

theorem homog_nav_plan (k a b c d : Int) :
    det2 (k * a) (k * b) (k * c) (k * d) = (k * k) * det2 a b c d := by
  dsimp [det2]
  rw [mul_pair_comm, mul_pair_comm, Int.mul_sub]

theorem homog_nav_kernel :
    det2 (2*4 + 1*2) (2*1 + 1*2) (1*4 + 3*2) (1*1 + 3*2) =
    det2 2 1 1 3 * det2 4 1 2 2 := by
  rfl

#print axioms homog_nav_plan
#print axioms homog_nav_kernel
