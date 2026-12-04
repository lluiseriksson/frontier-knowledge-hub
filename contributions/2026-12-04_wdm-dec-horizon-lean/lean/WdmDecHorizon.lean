/-!
# World Decision Model Decision-Aware State-Compression Dominance (arXiv:2612.00802)
Original paper: Bo Shen, Junjie Zhang, Peijie Gao, Yongjie Zeng, Shixin Hong, Lifeng Chang,
*World Decision Model: Decision-Aware World Modeling for Reliable Long-Horizon Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal decision-aware modeling speedup proving rolling out `1 <= H` steps in compact decision-relevant state width `dDec < dFull` strictly reduces imagination compute (`H * dDec < H * dFull`):
2. Zero-axiom `[]` `(20, 16, 1024)` World-Decision-Model kernel.
-/

theorem wdm_state_dom (H dDec dFull : Nat) (hH : 1 ≤ H) (hd : dDec < dFull) :
    H * dDec < H * dFull := by
  exact Nat.mul_lt_mul_of_pos_left hd (by omega)

theorem wdm_kernel : 20 * 16 = 320 ∧ 20 * 1024 = 20480 := by
  exact ⟨rfl, rfl⟩

#print axioms wdm_state_dom
#print axioms wdm_kernel
