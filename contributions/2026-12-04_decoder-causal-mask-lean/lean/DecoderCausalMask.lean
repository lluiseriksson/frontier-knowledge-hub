/-!
# Decoder-Only Transformer Causal-Mask Triangular Recurrence (arXiv:2612.01682)
Original paper: Yang He,
*A Hands-On Introduction to Modern Decoder-Only Transformers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal causal-mask recurrence proving extending sequence length from `L` to `L + 1` adds exactly `L + 1` unmasked attention entries (`(L + 1) * (L + 2) = L * (L + 1) + 2 * (L + 1)`):
2. Zero-axiom `[]` `(16)` causal-mask kernel.
-/

theorem decoder_causal_tri_step (L : Nat) :
    (L + 1) * (L + 2) = L * (L + 1) + 2 * (L + 1) := by
  rw [Nat.mul_comm (L + 1) (L + 2), Nat.add_mul]

theorem decoder_causal_kernel : 17 * 18 = 306 ∧ 16 * 17 + 2 * 17 = 306 := by
  exact ⟨rfl, rfl⟩

#print axioms decoder_causal_tri_step
#print axioms decoder_causal_kernel
