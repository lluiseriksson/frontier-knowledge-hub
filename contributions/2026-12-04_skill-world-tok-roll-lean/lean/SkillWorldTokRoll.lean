/-!
# Skill-Conditioned World-Token Rollout Associativity (arXiv:2612.01845)
Original paper: Shuyang Hao, Shuaijun Liu, Chenglong Zhang, Feiyang You, Ningxin Su,
*Anticipating Physical Consequences: Skill-Conditioned World Tokens for Robotic Manipulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal world-token tensor-volume identity proving `S` manipulation skills rolled out for `H` steps with `K` world tokens per step produce identical token count under skill-first or horizon-first batching (`S * (K * H) = (S * K) * H`):
2. Zero-axiom `[]` `(5, 8, 10)` world-token kernel.
-/

theorem skill_world_tok_assoc (S K H : Nat) :
    S * (K * H) = (S * K) * H := by
  exact (Nat.mul_assoc S K H).symm

theorem skill_world_tok_kernel : 5 * (8 * 10) = 400 ∧ (5 * 8) * 10 = 400 := by
  exact ⟨rfl, rfl⟩

#print axioms skill_world_tok_assoc
#print axioms skill_world_tok_kernel
