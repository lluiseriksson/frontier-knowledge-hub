/-!
# Function-Space Sensitivity Mixed-Precision Quantization Bit-Budget Savings (arXiv:2612.03270)
Original paper: Ravi Dhiman,
*Where Compression Hurts: Function-Space Sensitivity for Mixed-Precision Neural Network Quantization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal mixed-precision savings proving assigning low bitwidth `bl <= bh` to `ll` insensitive layers while keeping `lh` sensitive layers at `bh` saves exact `ll * (bh - bl)` weight bits per parameter block:
2. Zero-axiom `[]` 32-layer INT8/INT4 mixed-precision kernel.
-/

theorem mixed_prec_quant_bit_savings (lh ll bl bh : Nat) (h : bl ≤ bh) :
    (lh + ll) * bh - (lh * bh + ll * bl) = ll * (bh - bl) := by
  rw [Nat.add_mul]
  have h1 : ll * bl + ll * (bh - bl) = ll * bh := by
    rw [← Nat.mul_add, Nat.add_sub_of_le h]
  omega

theorem mixed_prec_kernel : (12 + 20) * 8 - (12 * 8 + 20 * 4) = 20 * (8 - 4) := by
  rfl

#print axioms mixed_prec_quant_bit_savings
#print axioms mixed_prec_kernel
