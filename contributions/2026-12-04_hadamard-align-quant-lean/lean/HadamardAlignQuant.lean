/-!
# Greedy Hadamard-Alignment 2x2 Walsh-Hadamard Energy Conservation (arXiv:2612.01389)
Original paper: Yun Ye, Zhaoqi Wu, Xueshu Wang, Cong Zhang, Zhonghua Sun, Yongbo Zhu,
*Less Random, More Incoherent: Greedy Hadamard Alignment for LLM Quantization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2x2 Hadamard-Parseval identity proving `(a + b) * (a + b) + (a - b) * (a - b) = 2 * (a * a + b * b)` for all integer weight pairs `(a, b)`:
2. Zero-axiom `[]` `(3, -1)` Hadamard-quantization kernel.
-/

theorem hadamard_2x2_parseval (a b : Int) :
    (a + b) * (a + b) + (a - b) * (a - b) = 2 * (a * a + b * b) := by
  have h1 : (a + b) * (a + b) = a * a + a * b + b * a + b * b := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  have h2 : (a - b) * (a - b) = a * a - a * b - b * a + b * b := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
  omega

theorem hadamard_2x2_kernel : ((3 : Int) + (-1)) * (3 + (-1)) + (3 - (-1)) * (3 - (-1)) = 20 ∧ 2 * ((3 : Int) * 3 + (-1) * (-1)) = 20 := by
  exact ⟨rfl, rfl⟩

#print axioms hadamard_2x2_parseval
#print axioms hadamard_2x2_kernel
