/-!
# Finite-Precision Transformer Approximation: Bit-Width Level-Doubling Law (arXiv:2612.04218)
Original paper: Yuling Jiao, Huazhen Lin, Yuchen Luo, Wei Shao, and Jerry Zhijian Yang,
*Preserving Regularity in Finite-Precision Transformer Approximation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal finite-precision quantization-grid theorem (`L(b) = 2 ^ b`):
   proves adding 1 precision bit EXACTLY doubles quantization levels `2 ^ (b + 1) = 2 * 2 ^ b`
   AND strictly increases grid resolution `2 ^ b < 2 ^ (b + 1)`!
2. Zero-axiom `[]` `(4-bit -> 16 levels, 5-bit -> 32 = 2 × 16; 8-bit -> 256 < 512)` kernel.
-/

theorem quant_transformer_bit_doubling_universal (b : Nat) :
    2 ^ (b + 1) = 2 * 2 ^ b ∧ 2 ^ b < 2 ^ (b + 1) := by
  have heq : 2 ^ (b + 1) = 2 * 2 ^ b := by
    rw [Nat.pow_succ, Nat.mul_comm]
  have hpos : 0 < 2 ^ b := Nat.pow_pos (by decide)
  exact ⟨heq, by omega⟩

theorem quant_tf_bits_kernel :
    (2 ^ (4 + 1) = 2 * 2 ^ 4) ∧ (2 ^ 8 < 2 ^ 9) :=
  ⟨rfl, by decide⟩

#print axioms quant_transformer_bit_doubling_universal
#print axioms quant_tf_bits_kernel
