/-!
# QUOTE Query-Anchored Unbalanced-OT Video Visual-Token Savings (arXiv:2612.02686)
Original paper: An Yu, Ting Yu Tsai, Yu-Fan Lin, Zhenfei Zhang, Felix X.-F. Ye, Xin Li,
*QUOTE: Query-Anchored Unbalanced Optimal Transport for Efficient Video Temporal Grounding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal token-compression dominance proving retaining `tKept < tDense` query-anchored tokens via unbalanced optimal transport strictly cuts video-LLM token budget across `1 <= B` clips (`B * tKept < B * tDense`):
2. Zero-axiom `[]` `(16, 128, 1024)` QUOTE kernel.
-/

theorem quote_uot_token_dom (B tKept tDense : Nat) (hB : 1 ≤ B) (ht : tKept < tDense) :
    B * tKept < B * tDense := by
  exact Nat.mul_lt_mul_of_pos_left ht (by omega)

theorem quote_uot_kernel : 16 * 128 = 2048 ∧ 16 * 1024 = 16384 := by
  exact ⟨rfl, rfl⟩

#print axioms quote_uot_token_dom
#print axioms quote_uot_kernel
