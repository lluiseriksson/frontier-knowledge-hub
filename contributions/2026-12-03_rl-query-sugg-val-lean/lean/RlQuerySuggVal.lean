/-!
# Production Search-in-the-Loop RL Query Suggestion Value Dominance (arXiv:2612.02013)
Original paper: Nayoung Choi, Xiaokai Wei, Shengjian Chen, Vincent Su, Jinho D. Choi,
*Personalized Query Suggestion via Reinforcement Learning with a Production Search Engine in the Loop*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal clickbait-rejection criterion proving a high-value query `(ctrB, valB)` beats clickbait `(ctrA, 0)` under joint reward `w1*ctr + w2*val` IFF `w1*(ctrA - ctrB) < w2*valB`:
2. Zero-axiom `[]` production query-suggestion kernel.
-/

theorem rl_query_value_beats_clickbait (w1 w2 ctrA ctrB valB : Int) :
    w1 * ctrA + w2 * 0 < w1 * ctrB + w2 * valB ↔ w1 * (ctrA - ctrB) < w2 * valB := by
  rw [Int.mul_sub]
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem rl_query_kernel : ((1 * 9 + 2 * 0) : Int) < 1 * 6 + 2 * 8 := by
  decide

#print axioms rl_query_value_beats_clickbait
#print axioms rl_query_kernel
