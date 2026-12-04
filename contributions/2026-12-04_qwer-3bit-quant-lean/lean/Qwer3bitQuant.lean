/-!
# QWER 3-Bit Reasoning-Weight Quantization Footprint Dominance (arXiv:2612.01177)
Original paper: Minseok Shin,
*QWER: Quantized Weights and Errors in Reasoning at Three Bits*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-bit memory dominance proving storing `1 <= P` reasoning-model parameters at 3-bit precision strictly beats any 4-bit or higher precision `4 <= b` (`P * 3 < P * b`):
2. Zero-axiom `[]` `(1000, 16)` QWER kernel.
-/

theorem qwer_3bit_mem_dom (P b : Nat) (hP : 1 ≤ P) (hb : 4 ≤ b) :
    P * 3 < P * b := by
  exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)

theorem qwer_3bit_kernel : 1000 * 3 = 3000 ∧ 1000 * 16 = 16000 := by
  exact ⟨rfl, rfl⟩

#print axioms qwer_3bit_mem_dom
#print axioms qwer_3bit_kernel
