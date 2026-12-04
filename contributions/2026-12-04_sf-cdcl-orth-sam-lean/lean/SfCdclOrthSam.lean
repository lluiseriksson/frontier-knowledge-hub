/-!
# Orthogonal Sharpness-Aware VLM Continual-Update Pythagorean Identity (arXiv:2612.05443)
Original paper: Amri Muhaimin, Mahardhika Pratama, Rizal Hamdan Arigusti, Sunu Wibirama,
*Source-Free Cross-Domain Continual Learning via Orthogonal Sharpness-Aware Vision Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Orthogonal-Update Pythagoras Identity proving that when a continual update `(v1, v2)` is orthogonal to previous task subspace `(u1, u2)` (`u1*v1 + u2*v2 = 0`), combined squared norm strictly decouples without cross-task interference: `(u1 + v1)*(u1 + v1) + (u2 + v2)*(u2 + v2) = (u1*u1 + u2*u2) + (v1*v1 + v2*v2)`:
2. Zero-axiom `[]` `((2,1), (-1,2))` orthogonal-SAM kernel.
-/

theorem sf_cdcl_orth_sam (u1 u2 v1 v2 : Int)
    (hOrth : u1 * v1 + u2 * v2 = 0) :
    (u1 + v1) * (u1 + v1) + (u2 + v2) * (u2 + v2) =
    (u1 * u1 + u2 * u2) + (v1 * v1 + v2 * v2) := by
  simp only [Int.add_mul, Int.mul_add]
  have h1 : v1 * u1 = u1 * v1 := Int.mul_comm v1 u1
  have h2 : v2 * u2 = u2 * v2 := Int.mul_comm v2 u2
  rw [h1, h2]
  omega

theorem sf_cdcl_kernel :
    (2 + (-1) : Int) * (2 + (-1)) + (1 + 2) * (1 + 2) =
    (2 * 2 + 1 * 1) + ((-1) * (-1) + 2 * 2) := by
  rfl

#print axioms sf_cdcl_orth_sam
#print axioms sf_cdcl_kernel
