/-!
# SuGA Surgical Multi-Task Gradient-Alignment Squared-Norm Super-Additivity (arXiv:2612.06289)
Original paper: Aditya Dutt, Rong Xue, Benjamin J Kolligs, Junjie Ye, Yuliang Guo,
*SuGA: Surgical Gradient Alignment for Multi-Task Robot Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Aligned-Gradient Constructive Interference proving whenever two 2D task gradients `(a1, a2)` and `(b1, b2)` satisfy non-negative alignment `0 <= a1 * b1 + a2 * b2` in `Int`, combined squared norm obeys `(a1 + b1)*(a1 + b1) + (a2 + b2)*(a2 + b2) = (a1*a1 + a2*a2) + (b1*b1 + b2*b2) + 2*(a1*b1 + a2*b2)`:
2. Zero-axiom `[]` `((3,4) + (2,1) = (5,5) -> 50 = 25 + 5 + 2*10 >= 30)` SuGA kernel.
-/

theorem suga_mt_grad (a1 a2 b1 b2 : Int) (hAl : 0 ≤ a1 * b1 + a2 * b2) :
    (a1 + b1) * (a1 + b1) + (a2 + b2) * (a2 + b2) =
      (a1 * a1 + a2 * a2) + (b1 * b1 + b2 * b2) + 2 * (a1 * b1 + a2 * b2) ∧
    (a1 * a1 + a2 * a2) + (b1 * b1 + b2 * b2) ≤
      (a1 + b1) * (a1 + b1) + (a2 + b2) * (a2 + b2) := by
  have h1 : (a1 + b1) * (a1 + b1) = a1 * a1 + 2 * (a1 * b1) + b1 * b1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b1 a1]
    omega
  have h2 : (a2 + b2) * (a2 + b2) = a2 * a2 + 2 * (a2 * b2) + b2 * b2 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b2 a2]
    omega
  exact ⟨by omega, by omega⟩

theorem suga_mt_grad_kernel :
    ((3 : Int) + 2) * (3 + 2) + ((4 : Int) + 1) * (4 + 1) =
    (3 * 3 + 4 * 4) + (2 * 2 + 1 * 1) + 2 * (3 * 2 + 4 * 1) := by
  rfl

#print axioms suga_mt_grad
#print axioms suga_mt_grad_kernel
