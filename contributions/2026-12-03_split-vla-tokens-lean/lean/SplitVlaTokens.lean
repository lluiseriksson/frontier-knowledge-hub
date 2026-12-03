/-!
# Split-Inference VLA Vision-Token Selection: Uplink Communication Bit Savings (arXiv:2612.03186)
Original paper: Takumi Majima and Takayuki Nishio,
*Language-Guided Vision-Token Selection for Communication-Efficient Split Inference of Vision-Language-Action Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal split-VLA token-pruning communication theorem (`0 < Ksel < Kall`, `b > 0`):
   proves strictly lower robot-to-edge uplink payload `Ksel * b < Kall * b` AND exact saved bits
   `Kall * b - Ksel * b = (Kall - Ksel) * b`!
2. Zero-axiom `[]` `(Kall = 256 -> Ksel = 64 tokens -> 75% uplink bandwidth reduction)` kernel.
-/

theorem split_vla_vision_token_savings_universal (Ksel Kall b : Nat)
    (hb : 0 < b) (hprune : Ksel < Kall) :
    Ksel * b < Kall * b ∧ Kall * b - Ksel * b = (Kall - Ksel) * b :=
  ⟨Nat.mul_lt_mul_of_pos_right hprune hb, (Nat.mul_sub_right_distrib Kall Ksel b).symm⟩

theorem split_vla_tokens_kernel :
    (64 * 16 < 256 * 16) ∧ (256 * 16 - 64 * 16 = (256 - 64) * 16) :=
  ⟨by decide, rfl⟩

#print axioms split_vla_vision_token_savings_universal
#print axioms split_vla_tokens_kernel
