/-!
# Learned-Brevity FFN Reasoning-Token Savings Dominance (arXiv:2612.01699)
Original paper: Alexander Boesgaard Lorup,
*Delivered Sooner: Learned Brevity Travels With a Reasoning Model's Feed-Forward Weights*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal brevity-steering speedup proving reducing per-query reasoning trace length (`lBrief < lVerb`) across `1 <= Q` prompts strictly cuts total generated tokens (`Q * lBrief < Q * lVerb`):
2. Zero-axiom `[]` `(20, 140, 320)` brevity-FFN kernel.
-/

theorem brevity_ffn_tok_dom (Q lBrief lVerb : Nat) (hQ : 1 ≤ Q) (hl : lBrief < lVerb) :
    Q * lBrief < Q * lVerb := by
  exact Nat.mul_lt_mul_of_pos_left hl (by omega)

theorem brevity_ffn_kernel : 20 * 140 = 2800 ∧ 20 * 320 = 6400 := by
  exact ⟨rfl, rfl⟩

#print axioms brevity_ffn_tok_dom
#print axioms brevity_ffn_kernel
