/-!
# NeuroBlu Quantized Clinical-Extraction Memory Dominance (arXiv:2612.01198)
Original paper: Deepali Kulkarni, Amey Girdhari, Padmagirisan Sai Subramanian, Mayowa Oyesanya, Leslie Way, Sarah Davison,
*NeuroBlu Medication Insights Model: Expert-Reviewed LLM Pre-Annotation and Quantization for Efficient Medication Extraction from Clinical Notes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal clinical-quantization savings proving quantizing `1 <= P` weights from `bHi` to strictly fewer bits `bLo < bHi` strictly shrinks GPU weight memory (`P * bLo < P * bHi`):
2. Zero-axiom `[]` `(8000, 4, 16)` NeuroBlu kernel.
-/

theorem neuroblu_quant_dom (P bLo bHi : Nat) (hP : 1 ≤ P) (hb : bLo < bHi) :
    P * bLo < P * bHi := by
  exact Nat.mul_lt_mul_of_pos_left hb (by omega)

theorem neuroblu_kernel : 8000 * 4 = 32000 ∧ 8000 * 16 = 128000 := by
  exact ⟨rfl, rfl⟩

#print axioms neuroblu_quant_dom
#print axioms neuroblu_kernel
