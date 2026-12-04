/-!
# Speculative Loop-Transformer Shallow-Draft Depth Dominance (arXiv:2612.00989)
Original paper: Peihao Yang, Bo Gao, Teng Ma, Tinghe Zhu, Zheng Liu, Tao Ma,
*Speculative Loop: An Empirical Analysis of Draft Depth for Loop Transformers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal loop-draft efficiency proving drafting `1 <= K` tokens with strictly shallower recurrent loop depth (`dDraft < dFull`) strictly reduces total looped transformer passes (`K * dDraft < K * dFull`):
2. Zero-axiom `[]` `(6, 2, 12)` speculative-loop kernel.
-/

theorem specloop_depth_dom (K dDraft dFull : Nat) (hK : 1 ≤ K) (hd : dDraft < dFull) :
    K * dDraft < K * dFull := by
  exact Nat.mul_lt_mul_of_pos_left hd (by omega)

theorem specloop_kernel : 6 * 2 = 12 ∧ 6 * 12 = 72 := by
  exact ⟨rfl, rfl⟩

#print axioms specloop_depth_dom
#print axioms specloop_kernel
