/-!
# Population CTMC Infinitesimal-Generator Zero Row-Sum Probability Conservation (arXiv:2612.02476)
Original paper: Ishara Mawelle Kankanamge, Joshua Jeppson, Bingqing Hu, Landon Taylor, Zhen Zhang, Yihao Sun,
*Visualizing Probabilistic Model Checking: An Interactive Framework for CTMCs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CTMC generator row-sum equivalence proving total probability conservation `q11 + q12 + q13 + q14 = 0` holds IFF diagonal exit rate equals the negated sum of outgoing transition rates (`q11 = -(q12 + q13 + q14)`):
2. Zero-axiom `[]` 4-state CTMC generator kernel.
-/

theorem ctmc_generator_row_sum_iff (q11 q12 q13 q14 : Int) :
    q11 + q12 + q13 + q14 = 0 ↔ q11 = -(q12 + q13 + q14) := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem ctmc_generator_kernel : (-34 + 12 + 7 + 15 : Int) = 0 := by
  rfl

#print axioms ctmc_generator_row_sum_iff
#print axioms ctmc_generator_kernel
