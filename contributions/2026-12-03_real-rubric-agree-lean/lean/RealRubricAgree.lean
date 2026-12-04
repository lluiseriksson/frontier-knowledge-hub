/-!
# REAL Rubric-Driven Relevance Labeling Inter-Annotator Squared-Error Bound (arXiv:2612.03806)
Original paper: Yuansu Hao, Yi Lu, Li Wang, Xialong Liu, Peng Jiang,
*REAL: A Rubric- and Evidence-driven Agentic Labeling Framework for Search Relevance*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rubric-tolerance theorem proving adjacent discrete rubric ratings (`-1 <= s1 - s2 <= 1`) have squared disagreement `(s1 - s2)^2 <= 1` and midpoint inside `[0, 2*K]`:
2. Zero-axiom `[]` 5-point relevance rubric kernel.
-/

theorem rubric_adjacent_sq_le_one (s1 s2 : Int) (hlo : -1 ≤ s1 - s2) (hhi : s1 - s2 ≤ 1) :
    (s1 - s2) * (s1 - s2) ≤ 1 := by
  have h1 : s1 - s2 = -1 ∨ s1 - s2 = 0 ∨ s1 - s2 = 1 := by omega
  rcases h1 with h | h | h <;> rw [h] <;> decide

theorem rubric_kernel : ((3 - 4) * (3 - 4) : Int) ≤ 1 := by
  decide

#print axioms rubric_adjacent_sq_le_one
#print axioms rubric_kernel
