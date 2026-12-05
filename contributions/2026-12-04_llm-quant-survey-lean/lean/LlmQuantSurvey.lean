/-!
# LLM Quantization Bit-Width Memory-Footprint Conservation Law (arXiv:2612.04985)
Original paper: Haotian Gao, Feng Zhang, Changya Li, Guanghua Yu, Yutong Tian, Xiaotong Zhang, Hong Yu, Han Liu,
*A Survey of Large Language Model Quantization: Representation, Optimization, System, Evaluation, Application and Frontier*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantized Footprint Reduction proving quantizing `1 <= P` parameters from `bFP` to `bQ < bFP` bits strictly cuts model memory `P * bQ < P * bFP` by exact savings `P * (bFP - bQ)`:
2. Zero-axiom `[]` `(7000 * 4 + 7000 * 12 = 7000 * 16)` LLM-quantization kernel.
-/

theorem llm_quant_survey (P bQ bFP : Nat) (hP : 1 ≤ P) (hB : bQ < bFP) :
    P * bQ < P * bFP ∧ P * bQ + P * (bFP - bQ) = P * bFP := by
  have h1 : P * bQ < P * bFP := Nat.mul_lt_mul_of_pos_left hB (by omega)
  have h2 : P * bQ + P * (bFP - bQ) = P * bFP := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hB)]
  exact ⟨h1, h2⟩

theorem llm_quant_survey_kernel :
    7000 * 4 < 7000 * 16 ∧ 7000 * 4 + 7000 * (16 - 4) = 7000 * 16 := by
  exact ⟨by decide, rfl⟩

#print axioms llm_quant_survey
#print axioms llm_quant_survey_kernel
