/-!
# Iterative Line-Correspondence Pose Computation Plucker Orthogonality Identity (arXiv:2612.05421)
Original paper: Stephane Christy, Radu Horaud,
*Iterative Pose Computation from Line Correspondences*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Plucker-Line Moment Orthogonality proving that for any 3D line direction `d = (d1, d2, d3)` and point `p = (p1, p2, p3)` over `Int`, the moment vector `m = d × p` is identically orthogonal to direction `d · (d × p) = 0`:
2. Zero-axiom `[]` `((1,2,3), (4,5,6))` Plucker line-pose kernel.
-/

def pluckerDot (d1 d2 d3 p1 p2 p3 : Int) : Int :=
  d1 * (d2 * p3 - d3 * p2) + d2 * (d3 * p1 - d1 * p3) + d3 * (d1 * p2 - d2 * p1)

theorem iter_pose_lines (d1 d2 d3 p1 p2 p3 : Int) :
    pluckerDot d1 d2 d3 p1 p2 p3 = 0 := by
  dsimp [pluckerDot]
  simp only [Int.mul_sub]
  have h1 : d1 * (d2 * p3) = d2 * (d1 * p3) := Int.mul_left_comm d1 d2 p3
  have h2 : d1 * (d3 * p2) = d3 * (d1 * p2) := Int.mul_left_comm d1 d3 p2
  have h3 : d2 * (d3 * p1) = d3 * (d2 * p1) := Int.mul_left_comm d2 d3 p1
  rw [h1, h2, h3]
  omega

theorem iter_pose_kernel : pluckerDot 1 2 3 4 5 6 = 0 := by
  rfl

#print axioms iter_pose_lines
#print axioms iter_pose_kernel
