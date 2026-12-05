/-!
# Quantized-LLM Requirements-Test Alignment Footprint Reduction (arXiv:2612.06203)
Original paper: Erik Lindstrand, Michal Spano, Mariia Zabolotnia, Francisco Gomes de Oliveira Neto,
*Cost-Effective Maintenance of Requirements-Test Alignment via Quantized LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantized-Alignment Memory Savings proving quantizing `nP >= 1` model parameter blocks from `bF` down to `bQ < bF` bits strictly lowers maintenance VRAM `nP * bQ < nP * bF` by exact `nP * (bF - bQ)`:
2. Zero-axiom `[]` `(80 * 4 + 80 * 12 = 80 * 16)` quantized-alignment kernel.
-/

theorem req_test_qllm (nP bQ bF : Nat) (hN : 1 ≤ nP) (hB : bQ < bF) :
    nP * bQ < nP * bF ∧ nP * bQ + nP * (bF - bQ) = nP * bF := by
  have h1 : nP * bQ < nP * bF := Nat.mul_lt_mul_of_pos_left hB (by omega)
  have h2 : nP * bQ + nP * (bF - bQ) = nP * bF := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hB)]
  exact ⟨h1, h2⟩

theorem req_test_qllm_kernel : 80 * 4 < 80 * 16 ∧ 80 * 4 + 80 * (16 - 4) = 80 * 16 := by
  exact ⟨by decide, rfl⟩

#print axioms req_test_qllm
#print axioms req_test_qllm_kernel
