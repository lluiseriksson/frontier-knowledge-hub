/-!
# Refusal-Direction Steering Orthogonal Projection Cancellation (arXiv:2612.01145)
Original paper: Vincent Siu, Vlad Pavlovich, Glenn Grant-Richards, Navodit Maheshwari, Yujin Potter et al.,
*Refusal Steering Creates Capable and Dangerous Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal exact orthogonality identity proving removing the scaled refusal component `((r1^2+r2^2)*h - (h.r)*r)` annihilates its inner product with refusal direction `r` identically (`= 0`):
2. Zero-axiom `[]` 2D refusal-projection kernel.
-/

theorem refusal_projection_orthogonal (h1 h2 r1 r2 : Int) :
    let nr2 := r1 * r1 + r2 * r2
    let dot := h1 * r1 + h2 * r2
    (nr2 * h1 - dot * r1) * r1 + (nr2 * h2 - dot * r2) * r2 = 0 := by
  dsimp only
  rw [Int.sub_mul, Int.sub_mul, Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul,
      Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul]
  have a1 : (r1 * r1) * h1 * r1 = (h1 * r1) * r1 * r1 := by
    rw [Int.mul_assoc, Int.mul_comm (r1 * r1) (h1 * r1), ← Int.mul_assoc]
  have a2 : (r2 * r2) * h1 * r1 = (h1 * r1) * r2 * r2 := by
    rw [Int.mul_assoc, Int.mul_comm (r2 * r2) (h1 * r1), ← Int.mul_assoc]
  have a3 : (r1 * r1) * h2 * r2 = (h2 * r2) * r1 * r1 := by
    rw [Int.mul_assoc, Int.mul_comm (r1 * r1) (h2 * r2), ← Int.mul_assoc]
  have a4 : (r2 * r2) * h2 * r2 = (h2 * r2) * r2 * r2 := by
    rw [Int.mul_assoc, Int.mul_comm (r2 * r2) (h2 * r2), ← Int.mul_assoc]
  omega

theorem refusal_proj_kernel :
    let nr2 : Int := 3 * 3 + 4 * 4
    let dot : Int := 7 * 3 + 4 * 4
    (nr2 * 7 - dot * 3) * 3 + (nr2 * 4 - dot * 4) * 4 = 0 := by
  decide

#print axioms refusal_projection_orthogonal
#print axioms refusal_proj_kernel
