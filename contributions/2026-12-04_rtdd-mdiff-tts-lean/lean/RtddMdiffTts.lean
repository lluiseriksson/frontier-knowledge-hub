/-!
# Reveal-Time Distribution Distillation Masked-Diffusion TTS Inference Speedup (arXiv:2612.05282)
Original paper: Akash Paswan, Srinivasan Umesh,
*Reveal Time Distribution Distillation: Accelerating Masked Diffusion Text to Speech*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Diffusion-Step Latency Savings proving distilling `sDist < sTea` unmasking steps at positive per-step transformer latency `1 <= cStep` strictly cuts synthesis wall time `sDist * cStep < sTea * cStep` by exact savings `(sTea - sDist) * cStep`.
2. Zero-axiom `[]` `(4 * 10 + 28 * 10 = 32 * 10)` masked-diffusion TTS kernel.
-/

theorem rtdd_mdiff_tts (sDist sTea cStep : Nat) (hS : sDist < sTea) (hC : 1 ≤ cStep) :
    sDist * cStep < sTea * cStep ∧ sDist * cStep + (sTea - sDist) * cStep = sTea * cStep := by
  refine ⟨Nat.mul_lt_mul_of_pos_right hS (by omega), ?_⟩
  have h1 : sDist + (sTea - sDist) = sTea := by omega
  calc sDist * cStep + (sTea - sDist) * cStep
      = (sDist + (sTea - sDist)) * cStep := (Nat.add_mul sDist (sTea - sDist) cStep).symm
    _ = sTea * cStep := by rw [h1]

theorem rtdd_mdiff_tts_kernel :
    4 * 10 < 32 * 10 ∧ 4 * 10 + (32 - 4) * 10 = 32 * 10 := by
  exact ⟨by decide, rfl⟩

#print axioms rtdd_mdiff_tts
#print axioms rtdd_mdiff_tts_kernel
