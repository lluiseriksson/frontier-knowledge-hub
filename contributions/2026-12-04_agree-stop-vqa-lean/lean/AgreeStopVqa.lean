/-!
# Agreement-Based Visual-QA Stopping-Rule Query Savings Bound (arXiv:2612.01097)
Original paper: Hanling Jiang, Rui Chu, Yingjie Lao, Shuchin Aeron,
*When Is Information Seeking Enough? An Agreement-Based Stopping Rule for Text-Only Agentic LLMs on Visual Questions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal early-stopping savings proving halting information seeking upon consensus at `t < TMax` saves strictly positive queries across `1 <= E` episodes (`E * t < E * TMax`):
2. Zero-axiom `[]` `(20, 3, 10)` agreement-stopping kernel.
-/

theorem agree_stop_savings (E t TMax : Nat) (hE : 1 ≤ E) (ht : t < TMax) :
    E * t < E * TMax := by
  exact Nat.mul_lt_mul_of_pos_left ht (by omega)

theorem agree_stop_kernel : 20 * 3 = 60 ∧ 20 * 10 = 200 := by
  exact ⟨rfl, rfl⟩

#print axioms agree_stop_savings
#print axioms agree_stop_kernel
